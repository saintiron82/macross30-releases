"""Bound the circular aircraft search in the generated Macross 30 PPU unit."""

import argparse
from pathlib import Path


def patch_unit(source):
    start = source.index("void func_00441DC4(ppu_context* ctx) {\n")
    end = source.index("\nvoid ", start + 1)
    body = source[start:end]
    entry = "void func_00441DC4(ppu_context* ctx) {\n"
    search = "loc_00442644:\n        ctx->gpr[29] = ppc_rldicl(ctx->gpr[31], 0, 32);"
    exit_label = "loc_00441FE0:\n        ctx->gpr[0] = vm_read64(ctx->gpr[1] + 0x1B0);"
    if body.count(search) != 1 or body.count(exit_label) != 1 or "aircraft_candidates_checked" in body:
        raise ValueError("Unexpected aircraft selection function")
    bounded = """loc_00442644:
        {
            // The rejected candidate path wraps. Once every candidate has
            // been checked, use the existing epilogue without changing the selection.
            const uint32_t begin = vm_read32(ctx->gpr[27] + 0x4);
            const uint32_t end = vm_read32(ctx->gpr[27] + 0x8);
            if (!begin || end <= begin || aircraft_candidates_checked >= (end - begin) / 4)
                goto loc_00441FE0;
            ++aircraft_candidates_checked;
        }
        ctx->gpr[29] = ppc_rldicl(ctx->gpr[31], 0, 32);"""
    body = body.replace(entry, entry + "        uint32_t aircraft_candidates_checked = 0;\n", 1)
    return source[:start] + body.replace(search, bounded, 1) + source[end:]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(patch_unit(args.source.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
