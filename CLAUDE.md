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
- **環境変数取得**: `~/.zshenv` と `~/.zprofile` を読み込んでから `os.environ` を使用

## ファイル構成

```
alfred-env/
├── info.plist          # Alfred workflow設定（スクリプト埋め込み）
└── icon.png            # アイコン（オプション）
```

## 実装要件

- シェルの環境変数を読み込むため `source ~/.zshenv` と `source ~/.zprofile` を実行
- `os.environ` を使用して環境変数を取得
- 引数がない場合は全環境変数を表示
- 引数がある場合は環境変数名で大文字小文字を無視してフィルタリング
- 選択時に値をクリップボードにコピー（arg経由）
