# 나의 AI 직원 001호 | 查老师并不渣 크리에이터 레이더

**언어 / Language:** [简体中文](../../README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [한국어](README.ko.md)

Bilibili 크리에이터 **查老师并不渣**를 위한 매일 콘텐츠 리서치 도우미입니다. 초보자를 위한 실용적인 AI 창작, 자동화, 업무 효율화와 WorkBuddy를 중심으로 자료를 모읍니다.

매일 브리핑은 세 가지를 다룹니다. AI 도구와 해외 진출·부업 기회, 학습할 가치가 있는 지식 영상, 수집 시각이 기록된 Bilibili 영상 데이터입니다. 검증하고 발전시킬 주제를 찾도록 돕지만, 영상의 성공이나 화제를 보장하지 않습니다. 영상 조회수를 크리에이터의 팔로워 증가 증거로 간주하지도 않습니다.

## 작동 방식

설정된 출처에서 후보 콘텐츠를 모으고 채널의 편집 기준으로 관련성을 평가합니다. 선정된 항목에서 중복을 제거하고 수량을 조절한 뒤 중국어 브리핑으로 만들어 WeChat에 전달합니다. **프로필**은 무엇을 고르고 어떻게 평가하며 어떤 형식으로 작성할지 정하고, 실행 설정은 출처와 수집 조건을 지정합니다. 인증 정보는 비공개 보안 설정에만 저장하세요.

## 설치 및 실행

프로덕션 작업은 GitHub Actions Ubuntu runner에서 실행되며 매일 베이징 시간 오전 6시로 예약되어 있습니다. 개인 컴퓨터를 켜둘 필요가 없습니다. AI 서비스 인증 정보와 WeChat 로그인 세션은 GitHub Actions의 보안 설정에 저장하고 공개 코드에 넣지 마세요.

Ubuntu에서 Git, Python 3.12, `uv`를 준비한 뒤 저장소를 clone하고 `uv sync --locked`를 실행합니다. `data/config.github.json`을 로컬 전용 `data/config.json`으로 복사하고, AI 인증 정보를 비공개 환경에 설정합니다. `uv run horizon-wechat login`으로 WeChat에 로그인한 후 `uv run --locked python -m scripts.production run`으로 실행을 확인하세요.

전체 안내와 중국어 파이프라인 다이어그램은 [중국어 README](../../README.md)에서 확인할 수 있습니다.
