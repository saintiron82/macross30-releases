# Macross 30 — Downloads

설치된 게임과 다음 실행 버전을 확인하고, 이 PC에 보관된 게임과 언어팩으로 전환할 수 있습니다.

720p~4K · 게임 0.4.0 최대 프레임 설정: 30 / 60 / 무제한.

**[런처 다운로드 / Download launcher / ランチャー](https://github.com/saintiron82/macross30-releases/releases/download/v0.3.20/Macross30-launcher-0.3.20.zip)**

게임 / Game **0.5.10** · 런처 / Launcher **0.3.20**

**[English installation and usage guide](README.en.md)** · [Release notes](https://github.com/saintiron82/macross30-releases/releases/tag/v0.5.10) · [Discord](https://discord.gg/WqaaJ6hTmY)

ZIP 압축 해제 → `Macross30Launcher.exe` 실행 → 플레이 언어 선택 → **플레이/업데이트** → 첫 설치 시 본인 정품에서 직접 덤프한 지원 일본판 ISO 선택.

플레이할 때마다 런처가 설치 시 등록한 원본 ISO의 SHA-256을 확인합니다. ISO를 다른 폴더나 드라이브로 옮겼다면 **ISO 설정**에서 새 위치를 선택하세요.

암호화된 ISO는 해당 이미지에 맞는 복호화 키가 필요합니다. 런처의 **ISO 설정**에서 직접 준비한 `.dkey` 또는 `.key` 파일을 선택하세요.

한국어·영어·러시아어 v6-r2·스페인어 v3·프랑스어 v2를 지원하며 일본어는 원본 데이터를 사용합니다. 러시아어·스페인어·프랑스어·영어 보정팩은 영어 기반팩을 함께 사용합니다. 번역·표시 검수는 계속 진행 중입니다. 모든 언어에서 실행·렌더링·진행 문제가 있을 수 있으며 제보를 받습니다. 런처가 사전 빌드 Windows 실행 파일과 선택한 언어팩을 설치합니다. 원본 EBOOT와 게임 데이터는 사용자 ISO에서 로컬로 준비합니다.

Windows 10/11 x64, D3D12 GPU, AVX2/SSE4.1 CPU가 필요합니다. 테스트 배포이며 원작과 다른 그래픽, 이벤트 미발생·오작동, 미션 진행 정지와 실행·조작·저장·오디오·번역 문제를 제보받습니다.

**본인 소유 정품에서 직접 덤프한 ISO만 사용하세요.** 비공식·비상업 팬 프로젝트이며 관련 권리자의 승인이나 제휴를 받은 프로젝트가 아닙니다. 원본 소유가 모든 복제·변경·배포를 자동 허용하는 것은 아닙니다. 관련 법과 이용 조건을 준수하세요. **권리자 요청이나 프로젝트 사정에 따라 사전 예고 없이 언제든 배포가 중단될 수 있습니다.**

## Source and attribution

The v0.3.9 tag preserves the frozen language-loader, launcher, installer and tooling source changes with hashes in release-baselines/0.3.9; retained renderer/link inputs remain identified by the 0.3.8 baseline. Precompiled game assets retain previously verified link inputs; this is not a claim of a fully self-hosted game build from this snapshot. Based on ps3recomp; its MIT license is retained at `vendor/ps3recomp-master/LICENSE`. Bundled third-party notices also apply. The English guide describes the current installation flow.


## 기존 런처 0.3.0 사용자

1. 런처 하단 **런처 업데이트**를 누르고 교체를 승인하세요.
2. 다시 열린 런처에서 기존 플레이 언어를 선택하고 **업데이트/플레이**를 눌러 게임 수정 파일도 적용하세요.
3. 자동 업데이트에 실패하면 최신 런처 ZIP을 받아 런처를 종료한 뒤 기존 런처 파일을 교체하세요.

기존 게임 설치 폴더와 저장 파일은 삭제하지 마세요. 원본 데이터 복구가 필요하면 기존에 사용하던 본인 소유 ISO를 지정하세요.


런처 0.3.2부터 실행 시 새 런처를 자동으로 다운로드·교체·재시작합니다. 게임 실행 중에는 런처를 유지하고 버튼에 실행 중으로 표시합니다. 기존 0.3.0/0.3.1은 런처 업데이트를 한 번 눌러 최신 버전으로 교체하세요. 게임은 0.3.10, 런처는 0.3.9, 한글·영어 기반팩은 0.3.8입니다. 러시아어 텍스트팩은 0.3.11(v6-r2), 영어·스페인어 텍스트팩은 0.3.10입니다.


게임 종료 후 런처의 **로그 → 마지막 플레이 로그 보내기**에서 내용을 확인하고 전송할 수 있습니다. 로그인 없이 운영진 전용 Discord 채널로 보내며 세이브는 선택 첨부입니다. ZIP은 로컬 bug-reports에 남습니다.

## ISO가 암호화되어 있다고 표시되는 경우

런처 0.3.7의 **ISO 설정**에서 ISO 식별 해시(SHA-1)를 확인하고 해당 이미지에 맞게 준비한 `.dkey` 또는 `.key` 파일을 선택하세요. 키 없음·파일 형식 오류·키 불일치를 구분해서 안내합니다. 키가 맞으면 원본을 보존하며 별도 ISO를 준비하므로 ISO 크기만큼의 추가 공간이 필요합니다. 이미 복호화된 ISO는 별도 디스크 키가 필요하지 않습니다.

## 0.3.9 업데이트 안내

인증서 오류(`CERTIFICATE_VERIFY_FAILED`)로 구버전 런처의 자동 업데이트가 막히면 위의 새 런처 ZIP을 직접 받아 교체하세요. 기존 설치 폴더와 세이브는 유지합니다. 실행 전 옵션은 다음 게임 실행부터 적용하며 실행 중에는 **게임 옵션 열기**를 사용합니다. HD는 기존 미리보기용 텍스처를 전투에서 사용하므로 기체별 색상 차이가 있을 수 있습니다.

## 0.3.10 시작 화면 핫픽스

0.3.9 이후 영어 등에서 검은 로딩 화면이 계속되면 기존 런처의 **플레이/업데이트**로 0.3.10을 받으세요. 긴 언어팩 경로가 잘려 설치 데이터를 인식하지 못하던 문제를 수정했습니다. 런처 0.3.9 표시는 정상입니다. 세이브와 설정은 유지합니다. 수정 소스와 해시는 `v0.3.10` 태그의 `release-baselines/0.3.10`에 보존합니다.

## 러시아어 v6-r2 표시 개선 (0.3.11)

러시아어 이용자는 기존 런처에서 **Русский → 플레이/업데이트**로 적용하세요. 격납고·파일럿 정보·옵션 문구 30곳을 줄였습니다. 게임/런처 재설치는 필요하지 않으며 폰트·자막·세이브는 유지합니다. 기존 영어 이미지와 잔존 일본어 값은 이번 변경에 포함하지 않습니다. 수정 규칙·도구·해시는 `v0.3.11` 태그와 `release-baselines/0.3.11`에 보존합니다.

**0.4.0:** F9 최대 프레임 30/60/무제한·진동·마우스 조작, 성능 및 번역 개선. 게임·언어팩 0.4.0 / 런처 0.3.9.
