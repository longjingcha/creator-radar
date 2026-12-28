# 🌅 Creator Radar｜役立つ情報を、あなたへ

**言語 / Language:** [简体中文](../../README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [한국어](README.ko.md)

**AIコンテンツレーダー** · 設定した中国国内・海外の公開プラットフォームから情報を集め、選別と重複除去を行い、出典付きの日次ブリーフィングを普段使うコミュニケーションツールへ届けることで、学ぶ価値のある内容や次の制作につながるヒントを見つけやすくします。

![Creator Radar — collect, filter, and deliver.](../assets/creator-radar-banner-en.svg)

現在の情報源はBilibili、Google News、GDELT、Hacker News、Reddit、Telegram、GitHub、RSS / Atomです。AIツール、自動化、オフィス効率、海外の機会、副業、知識系コンテンツに関する情報を扱います。本番ワークフローの送信先は現在WeChatです。Markdown、メール、GitHub Pages、Webhookも設定により利用できます。

## 仕組み

**収集 → 統合 → テーマ別に振り分け → 評価と選別 → ブリーフィング作成 → 配信。**編集プロファイルが採用基準、評価方法、出力形式を定義します。情報源、対象期間、モデル、件数は実行設定で指定します。収集した候補がすべて掲載されるわけではありません。

![Horizonの情報処理フロー：公開情報源からProfileのルールで選別し、ブリーフィングを配信します。](../assets/creator-radar-principle-en.png)

図は一般的な構成を示します。各プラットフォームへの接続には、公開API、利用許可、対応アダプターが必要です。このプロジェクトで現在設定されている情報源と配信先は中国語のメインREADMEをご覧ください。

## インストールとデプロイ

本番ワークフローはGitHub ActionsのUbuntu runnerで、北京時間の毎朝6時に実行予定です。個人のPCを起動したままにする必要はありません。AIサービスの認証情報とWeChatのログインセッションはGitHub Actionsの安全な設定に保存し、公開リポジトリへ値をコミットしないでください。

Ubuntuで使う場合は、Git、Python 3.12、`uv`を用意し、リポジトリをcloneして`uv sync --locked`を実行します。`data/config.github.json`をローカル専用の`data/config.json`へコピーし、AI認証情報をローカル環境だけに設定します。`uv run horizon-wechat login`でWeChatにログインし、`uv run --locked python -m scripts.production run`で動作を試してください。

詳しい手順とフロー図は[中国語のメインREADME](../../README.md)をご覧ください。
