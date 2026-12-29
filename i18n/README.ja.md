<div align="center">

# 🌅 Creator Radar｜役立つ情報を、あなたへ

<p><strong>AIコンテンツレーダー · 国内外の公開情報を選別し、出典付きのブリーフィングを普段使うツールへ届けます。</strong></p>

<p><img src="../assets/creator-radar-banner-en.svg" alt="Creator Radar banner" width="100%"></p>

<p>言語 / Language: <a href="../../README.md">简体中文</a> · <a href="README.en.md">English</a> · <a href="README.ja.md">日本語</a> · <a href="README.fr.md">Français</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.ko.md">한국어</a></p>

</div>

現在の情報源はBilibili、Google News、GDELT、Hacker News、Reddit、Telegram、GitHub、RSS / Atomです。AIツール、自動化、オフィス効率、海外の機会、副業、知識系コンテンツに関する情報を扱います。本番ワークフローの送信先は現在WeChatです。Markdown、メール、GitHub Pages、Webhookも設定により利用できます。

## 仕組み

**収集 → 統合 → テーマ別に振り分け → 評価と選別 → ブリーフィング作成 → 配信。**編集プロファイルが採用基準、評価方法、出力形式を定義します。情報源、対象期間、モデル、件数は実行設定で指定します。収集した候補がすべて掲載されるわけではありません。

![Horizonの情報処理フロー：公開情報源からProfileのルールで選別し、ブリーフィングを配信します。](../assets/creator-radar-principle-en.png)

図は一般的な構成を示します。各プラットフォームへの接続には、公開API、利用許可、対応アダプターが必要です。このプロジェクトで現在設定されている情報源と配信先は中国語のメインREADMEをご覧ください。

## インストールとデプロイ

本番ワークフローはGitHub ActionsのUbuntu runnerで、北京時間の毎日1時07分と8時07分に実行予定です。個人のPCを起動したままにする必要はありません。AIサービスの認証情報とWeChatのログインセッションはGitHub Actionsの安全な設定に保存し、公開リポジトリへ値をコミットしないでください。

Ubuntuで使う場合は、Git、Python 3.12、`uv`を用意し、リポジトリをcloneして`uv sync --locked`を実行します。`data/config.github.json`をローカル専用の`data/config.json`へコピーし、AI認証情報をローカル環境だけに設定します。`uv run horizon-wechat login`でWeChatにログインし、`uv run --locked python -m scripts.production run`で動作を試してください。

詳しい手順とフロー図は[中国語のメインREADME](../../README.md)をご覧ください。
