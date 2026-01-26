# alfred-env

Alfredで環境変数を参照・検索するworkflow。

## 概要

キーワード `env` を使って環境変数を操作する。

## 機能

1. **一覧表示**: `env` と入力すると全環境変数をリスト表示
2. **検索**: `env PATH` のように入力すると環境変数名でフィルタリング
3. **コピー**: 選択した環境変数の値をクリップボードにコピー

## 技術仕様

- **言語**: /bin/zsh + Python 3（info.plist内に埋め込み）
- **出力形式**: Alfred Script Filter JSON
- **環境変数取得**: `~/.zshenv`、`~/.zprofile`、`~/.zshrc` を読み込んでから `os.environ` を使用
- **Keyboard Maestro変数**: AppleScript経由で `Keyboard Maestro Engine` から取得（オプション）

## ファイル構成

```text
alfred-env/
├── info.plist                      # Alfred workflow設定（スクリプト埋め込み）
└── .github/
    ├── workflows/release.yml       # 自動リリース（タグからバージョン同期）
    └── dependabot.yml              # GitHub Actions自動更新
```

## 実装要件

- シェルの環境変数を読み込むため `source ~/.zshenv`、`source ~/.zprofile`、`source ~/.zshrc` を実行
- `os.environ` を使用して環境変数を取得
- 引数がない場合は全環境変数を表示
- 引数がある場合は環境変数名で大文字小文字を無視してフィルタリング
- 選択時に値をクリップボードにコピー（arg経由）

## 動作確認

Alfredなしでターミナルから確認可能:

```bash
source ~/.zshenv 2>/dev/null
source ~/.zprofile 2>/dev/null
source ~/.zshrc 2>/dev/null
export ALFRED_QUERY="PATH"  # 検索クエリ（空文字で全件）
python3 << 'EOF'
import json, os, subprocess
query = os.environ.get("ALFRED_QUERY", "").upper()
items = []

# 環境変数
for k, v in sorted(os.environ.items())[:5]:
    if query and query not in k.upper():
        continue
    items.append({"title": k, "subtitle": v[:80]})

# Keyboard Maestro変数（オプション）
try:
    result = subprocess.run(
        ["osascript", "-e", 'tell application "Keyboard Maestro Engine" to get name of variables'],
        capture_output=True, text=True, timeout=2
    )
    if result.returncode == 0 and result.stdout.strip():
        for name in [v.strip() for v in result.stdout.strip().split(",")][:3]:
            if query and query not in name.upper():
                continue
            items.append({"title": f"[KM] {name}", "subtitle": "(KM variable)"})
except Exception:
    pass

if not items:
    items.append({"title": "変数が見つかりません", "subtitle": f"検索: {query}", "valid": False})
print(json.dumps({"items": items}, indent=2, ensure_ascii=False))
EOF
```
