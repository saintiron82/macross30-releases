"""Base door hold fix for the lifted PPU unit 000 (callbacks 0x133F8 and 0x1353C).

Ground truth (public build, original one-frame step, 30 FPS, base m50):
  static hold, state 0 (cursor -1, end 1): stored phase 0, -1, 0, -1 ...; advanced 0, 1, 0, 1
  static hold, state 3 (cursor 31, end 33): stored 32, 31 ...; advanced 32, 33
  opening hold, state 2 (end 30): stored 29; advanced 30
Every integer frame of the door clip is a different door look (red fixed, green
openable, open), so a phase between or outside these frames changes the door.

func_000BFC70 adds elapsed * [0xAC1928] frames to the track phase and evaluates
the pose; the callback then rewinds when int(phase) == end. With elapsed-time
steps the phase becomes fractional or steps over end.

Static hold: accumulate the advance per track and apply it only in whole frames,
one original step at a time (advance one frame, rewind at end). Updates without
a whole frame draw the same frame as the previous update. A phase outside the
hold window restarts at the cursor. Opening hold: the opening plays smoothly, and
once the phase reaches end-1 the update draws end and stores end-1, as originally.
The phase is placed before the advance and the exact result written after it.
"""
import argparse
from pathlib import Path


HEADER = r'''#include <unordered_map>
#include <cmath>
/* Base door hold: sub-frame advance carried per clip track (see patch_base_door_hold.py). */
static std::unordered_map<uint32_t, double> macross_door_hold_time;
static bool macross_door_hold_track(uint32_t actor, uint32_t* track, float* rate)
{
    const uint32_t anim = vm_read32(actor + 0x34);
    if (!anim) return false;
    const int32_t index = (int32_t)vm_read32(anim + 0x4);
    const uint32_t tracks = vm_read32(anim + 0x10);
    if (!tracks || index < 0 || index >= (int32_t)vm_read32(anim + 0xC)) return false;
    *track = tracks + (uint32_t)index * 0x28;
    const uint32_t raw = vm_read32(0x00AC1928);
    memcpy(rate, &raw, sizeof(*rate));
    return std::isfinite(*rate) && *rate > 0.0f;
}
static float macross_door_read_phase(uint32_t track)
{
    const uint32_t raw = vm_read32(track + 0x4);
    float phase;
    memcpy(&phase, &raw, sizeof(phase));
    return phase;
}
static void macross_door_write_phase(uint32_t track, float phase)
{
    uint32_t raw;
    memcpy(&raw, &phase, sizeof(raw));
    vm_write32(track + 0x4, raw);
}

'''

STATIC_PRE = r'''        uint32_t macross_hold_track = 0;
        float macross_hold_store = 0.0f;
        {
            float rate;
            const uint32_t actor = (uint32_t)ctx->gpr[29];
            if (macross_door_hold_track(actor, &macross_hold_track, &rate)) {
                const int32_t cursor = (int32_t)vm_read32(actor + 0x210);
                const int32_t end = (int32_t)vm_read32(actor + 0x214);
                const double step = ctx->fpr[31] * (double)rate;
                float stored = macross_door_read_phase(macross_hold_track);
                if (end > cursor + 1 && std::isfinite(step) && step >= 0.0) {
                    if (!std::isfinite(stored) || stored < (float)cursor || stored >= (float)end ||
                        stored != std::floor(stored))
                        stored = (float)cursor;
                    auto found = macross_door_hold_time.find(macross_hold_track);
                    const bool fresh = found == macross_door_hold_time.end();
                    double& carry = macross_door_hold_time[macross_hold_track];
                    carry += step;
                    int frames = (int)std::floor(carry + 1e-6);
                    if (frames < 0) frames = 0;
                    carry -= frames;
                    if (carry < 0.0) carry = 0.0;
                    float drawn;
                    if (frames == 0) {
                        drawn = (!fresh && (int32_t)stored == cursor) ? (float)end : stored;
                        macross_hold_store = stored;
                    } else {
                        float p = stored;
                        for (int i = 1; i < frames && i < 64; ++i) {
                            p += 1.0f;
                            if ((int32_t)p == end) p = (float)cursor;
                        }
                        drawn = p + 1.0f;
                        macross_hold_store = ((int32_t)drawn == end) ? (float)cursor : drawn;
                    }
                    macross_door_write_phase(macross_hold_track, (float)((double)drawn - step));
                } else {
                    macross_hold_track = 0;
                }
            }
        }
'''

STATIC_POST = r'''        if (macross_hold_track) {
            macross_door_write_phase(macross_hold_track, macross_hold_store);
            goto loc_0001350C;
        }
'''

OPEN_PRE = r'''        uint32_t macross_hold_track = 0;
        float macross_hold_drawn = 0.0f;
        {
            float rate;
            const uint32_t actor = (uint32_t)ctx->gpr[31];
            if (macross_door_hold_track(actor, &macross_hold_track, &rate)) {
                const int32_t end = (int32_t)vm_read32(actor + 0x214);
                const double step = ctx->fpr[31] * (double)rate;
                const float phase = macross_door_read_phase(macross_hold_track);
                if (std::isfinite(phase) && std::isfinite(step) && step >= 0.0 &&
                    (phase >= (float)(end - 1) || (double)phase + step > (double)end)) {
                    macross_hold_drawn = (float)end;
                    macross_door_write_phase(macross_hold_track, (float)((double)end - step));
                } else {
                    macross_hold_track = 0;
                }
            }
        }
'''

OPEN_POST = r'''        if (macross_hold_track)
            macross_door_write_phase(macross_hold_track, macross_hold_drawn);
'''


def body(src, name):
    start = src.index(f'void {name}(ppu_context* ctx) {{\n')
    return start, src.index('\nvoid ', start + 1)


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f'expected one match: {old[:60]!r}')
    return text.replace(old, new, 1)


def patch(src):
    s, _ = body(src, 'func_000133F8')
    src = src[:s] + HEADER + src[s:]
    s, e = body(src, 'func_000133F8')
    f = src[s:e]
    call = ('        ctx->fpr[1] = ctx->fpr[31];\n'
            '        ctx->gpr[3] = ctx->gpr[30] | ctx->gpr[30];\n'
            '        ctx->lr = 0x00013454; func_000BFC70(ctx); DRAIN_TRAMPOLINE(ctx);\n')
    # Declarations before the first branch so no goto crosses an initialisation.
    head = '        uint64_t _cs_31 = ctx->gpr[31];\n'
    f = replace_once(f, head, head + '        uint32_t macross_hold_track = 0;\n        float macross_hold_store = 0.0f;\n')
    pre = STATIC_PRE.replace('        uint32_t macross_hold_track = 0;\n        float macross_hold_store = 0.0f;\n', '')
    f = replace_once(f, call, pre + call + STATIC_POST)
    src = src[:s] + f + src[e:]
    s, e = body(src, 'func_0001353C')
    f = src[s:e]
    call = ('        ctx->fpr[1] = ctx->fpr[31];\n'
            '        ctx->gpr[3] = ctx->gpr[31] | ctx->gpr[31];\n'
            '        ctx->lr = 0x00013588; func_000BFC70(ctx); DRAIN_TRAMPOLINE(ctx);\n')
    head = '        uint64_t _cs_31 = ctx->gpr[31];\n'
    f = replace_once(f, head, head + '        uint32_t macross_hold_track = 0;\n        float macross_hold_drawn = 0.0f;\n')
    pre = OPEN_PRE.replace('        uint32_t macross_hold_track = 0;\n        float macross_hold_drawn = 0.0f;\n', '')
    f = replace_once(f, call, pre + call + OPEN_POST)
    return src[:s] + f + src[e:]


def main():
    parser = argparse.ArgumentParser(description='Apply the base door hold fix to ppu_recomp_000.cpp.')
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    args.output.write_text(patch(args.source.read_text(encoding='utf-8')), encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
