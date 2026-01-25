# alfred-env

Alfredで環境変数を参照・検索・展開するworkflow。

## 概要

キーワード `env` を使って環境変数を操作する。

## 機能

1. **一覧表示**: `env` と入力すると全環境変数をリスト表示
2. **検索**: `env PATH` のように入力すると環境変数名でフィルタリング
3. **値展開**: 選択した環境変数の値をクリップボードにコピー

## 技術仕様

- **言語**: Python 3（標準ライブラリのみ使用）
- **出力形式**: Alfred Script Filter JSON
- **文字エンコーディング**: UTF-8

## ファイル構成

```
alfred-env/
├── info.plist          # Alfred workflow設定
├── env.py              # メインスクリプト
└── icon.png            # アイコン（オプション）
```

## Alfred Script Filter JSON形式

```json
{
  "items": [
    {
      "title": "環境変数名",
      "subtitle": "値",
      "arg": "値",
      "icon": { "path": "icon.png" }
    }
  ]
}
```

## 実装要件

- `os.environ` を使用して環境変数を取得
- 引数がない場合は全環境変数を表示
- 引数がある場合は環境変数名で大文字小文字を無視してフィルタリング
- 選択時に値をクリップボードにコピー（arg経由）
