# 私のAI社員001号｜「查老师并不渣」のクリエイター向けレーダー

**言語 / Language:** [简体中文](../../README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [한국어](README.ko.md)

これはBilibiliクリエイター「查老师并不渣」のための毎日のコンテンツ調査アシスタントです。AIを使った制作、自動化、オフィス業務の効率化、WorkBuddyを学ぶ初心者に役立つ情報を集めます。

毎日のブリーフィングでは、AIツール・海外展開・副業の機会、参考になる知識系動画、取得時刻付きのBilibili動画データを扱います。制作のヒントを見つけるための資料であり、ヒットを保証するものではありません。動画の再生数だけからクリエイターのフォロワー増加を判断することもありません。

## 仕組み

複数の情報源から候補を集め、チャンネルの編集ルールに沿って関連性と価値を評価します。選ばれた内容は重複を整理し、件数を調整して中国語のブリーフィングにまとめ、WeChatへ送ります。Profileは編集ルール、設定ファイルは情報源や期間などの実行パラメーターを定義します。認証情報は安全な設定で管理します。

## 実行とインストール

本番処理はGitHub ActionsのUbuntu runnerで、北京時間の毎朝6時に実行予定です。PCの電源を入れておく必要はありません。AIサービスの認証情報とWeChatのログイン情報はGitHub Actionsの安全設定に保存し、公開リポジトリにコミットしないでください。

Ubuntuで手動実行するには、Git、Python 3.12、`uv`を用意してリポジトリをcloneし、`uv sync --locked`を実行します。`data/config.github.json`を`data/config.json`にコピーしてローカル設定を作成し、AI認証情報をローカル環境だけで設定します。その後、`uv run horizon-wechat login`でログインし、`uv run --locked python -m scripts.production run`で試します。

[中文 README](../../README.md)には詳しい設定と中文の処理フロー図があります。
