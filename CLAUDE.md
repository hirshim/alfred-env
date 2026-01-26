# alfred-env

Alfredで環境変数・Keyboard Maestro変数を参照・検索するworkflow。

## 概要

- キーワード `env` でシェル環境変数を検索
- キーワード `envkm` でKeyboard Maestro変数を検索

## 機能

### env（環境変数）

1. **一覧表示**: `env` と入力すると全環境変数をリスト表示
2. **検索**: `env PATH` のように入力すると環境変数名でフィルタリング
3. **コピー**: Enter で値をコピー、Cmd+Enter で変数名をコピー

### envkm（Keyboard Maestro変数）

1. **一覧表示**: `envkm` と入力すると全KM変数をリスト表示
2. **検索**: `envkm name` のように入力すると変数名でフィルタリング
3. **コピー**: Enter で値をコピー、Cmd+Enter で変数名をコピー

## 技術仕様

- **言語**: /bin/zsh + Python 3（info.plist内に埋め込み）
- **出力形式**: Alfred Script Filter JSON
- **環境変数取得**: `~/.zshenv`、`~/.zprofile`、`~/.zshrc` を読み込んでから `os.environ` を使用
- **KM変数取得**: AppleScript経由で Keyboard Maestro Engine から取得

## ファイル構成

```text
alfred-env/
├── info.plist                      # Alfred workflow設定（スクリプト埋め込み）
├── icon.png                        # ワークフローアイコン
└── .github/
    ├── workflows/release.yml       # 自動リリース（タグからバージョン同期）
    └── dependabot.yml              # GitHub Actions自動更新
```

## 実装要件

### env

- シェルの環境変数を読み込むため `source ~/.zshenv`、`source ~/.zprofile`、`source ~/.zshrc` を実行
- `os.environ` を使用して環境変数を取得
- 引数がない場合は全環境変数を表示
- 引数がある場合は環境変数名で大文字小文字を無視してフィルタリング

### envkm

- AppleScriptで `Keyboard Maestro Engine` から変数一覧を取得
- 各変数の値を個別に取得（getvariable コマンド）
- 変数名のエスケープ処理（バックスラッシュ、ダブルクォート）
- KMが起動していない場合はエラーを表示

## 動作確認

### 環境変数（Alfredなしでターミナルから確認可能）

```bash
source ~/.zshenv 2>/dev/null
source ~/.zprofile 2>/dev/null
source ~/.zshrc 2>/dev/null
export ALFRED_QUERY="PATH"  # 検索クエリ（空文字で全件）
python3 -c '
import json, os
query = os.environ.get("ALFRED_QUERY", "").upper()
items = [{"title": k, "subtitle": v[:80]} for k, v in sorted(os.environ.items()) if not query or query in k.upper()]
if not items:
    items.append({"title": "環境変数が見つかりません", "subtitle": f"検索: {query}", "valid": False})
print(json.dumps({"items": items[:5]}, indent=2, ensure_ascii=False))
'
```

### KM変数（Keyboard Maestroが起動している必要あり）

```bash
osascript -e 'tell application "Keyboard Maestro Engine" to get name of variables'
```
