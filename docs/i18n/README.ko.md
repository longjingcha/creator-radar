<div align="center">

# 🌅 Creator Radar｜유용한 정보를 내게 바로

<p><strong>AI 콘텐츠 레이더 · 공개 정보를 선별해 출처가 담긴 브리핑을 평소 사용하는 채널로 전달합니다.</strong></p>

<p><img src="../assets/creator-radar-banner-en.svg" alt="Creator Radar banner" width="100%"></p>

<p>언어 / Language: <a href="../../README.md">简体中文</a> · <a href="README.en.md">English</a> · <a href="README.ja.md">日本語</a> · <a href="README.fr.md">Français</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.ko.md">한국어</a></p>

</div>

현재 출처에는 Bilibili, Google News, GDELT, Hacker News, Reddit, Telegram, GitHub, RSS / Atom이 포함됩니다. AI 도구, 자동화, 업무 효율, 해외 기회, 부업, 교육 콘텐츠를 살펴봅니다. 현재 프로덕션 설정은 중국어 브리핑을 WeChat으로 보냅니다. 설정에 따라 Markdown, 이메일, GitHub Pages, Webhook도 사용할 수 있습니다.

## 작동 방식

**수집 → 통합 → 주제별 분류 → 평가와 필터링 → 브리핑 작성 → 전달.** 편집 프로필은 어떤 내용을 선택하고 어떻게 평가하고 정리할지 정합니다. 실행 설정은 출처, 기간, 모델, 항목 수를 지정합니다. 수집된 모든 정보가 브리핑에 포함되지는 않습니다.

![Horizon 정보 처리 흐름: 공개 출처의 콘텐츠를 프로필 규칙으로 선별한 뒤 브리핑을 만들어 전달합니다.](../assets/creator-radar-principle-en.png)

이 그림은 일반적인 구조를 보여 줍니다. 특정 플랫폼에 연결하려면 공개 API, 이용 권한, 지원되는 어댑터가 필요합니다. 현재 이 프로젝트에서 설정된 출처와 전달 채널은 중국어 메인 README에서 확인하세요.

## 설치 및 배포

프로덕션 작업은 GitHub Actions Ubuntu runner에서 실행되며 매일 베이징 시간 오전 1시 7분과 오전 8시 7분으로 예약되어 있습니다. 개인 컴퓨터를 켜둘 필요는 없습니다. AI 서비스 인증 정보와 WeChat 로그인 세션은 GitHub Actions의 보안 설정에 저장하고 실제 값을 공개 저장소에 커밋하지 마세요.

Ubuntu에서 Git, Python 3.12, `uv`를 준비하고 저장소를 clone한 뒤 `uv sync --locked`를 실행합니다. `data/config.github.json`을 Git에서 제외되는 로컬 `data/config.json`으로 복사하고 AI 인증 정보는 개인 환경에만 설정합니다. `uv run horizon-wechat login`으로 WeChat에 로그인한 후 `uv run --locked python -m scripts.production run`으로 테스트하세요.

전체 안내와 파이프라인 다이어그램은 [중국어 메인 README](../../README.md)에서 확인할 수 있습니다.
