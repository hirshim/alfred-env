# alfred-env

Alfredで環境変数を検索・コピーするworkflow。

## インストール

[Releases](../../releases/latest)から`alfred-env.alfredworkflow`をダウンロードしてダブルクリック。

### 開発者向け

```bash
git clone https://github.com/hirshim/alfred-env.git
cd alfred-env
zip -r alfred-env.alfredworkflow info.plist
open alfred-env.alfredworkflow
```

## 使い方

| 入力 | 動作 |
|------|------|
| `env` | 環境変数を表示 |
| `env PATH` | 環境変数を検索 |
| `envkm` | Keyboard Maestro変数を表示 |
| `envkm name` | KM変数を検索 |
| Enter | 値をクリップボードにコピー |
| Cmd+Enter | 変数名をコピー |
| Cmd+L | Large Typeで全文表示 |

## リリース方法

```bash
git tag vX.Y.Z
git push origin vX.Y.Z
```

GitHub Actionsが自動で`.alfredworkflow`を作成してリリースに添付（バージョンはタグから自動設定）。

## 対応する変数

| キーワード | 対象                   |
|------------|------------------------|
| `env`      | シェル環境変数         |
| `envkm`    | Keyboard Maestro変数   |

`envkm`はKeyboard Maestroが起動している必要があります。

## 動作要件

- Alfred 5 (Powerpack)
- macOS (zsh)
- Python 3
- Keyboard Maestro（オプション）

## ライセンス

MIT
