# alfred-env

Alfredで環境変数を検索・コピーするworkflow。

## インストール

[Releases](../../releases/latest)から`alfred-env.alfredworkflow`をダウンロードしてダブルクリック。

### 開発者向け

```bash
git clone https://github.com/YOUR_USERNAME/alfred-env.git
cd alfred-env
zip -r alfred-env.alfredworkflow info.plist env.py
open alfred-env.alfredworkflow
```

## 使い方

| 入力 | 動作 |
|------|------|
| `env` | 全環境変数を表示 |
| `env PATH` | PATHを含む変数を検索 |
| Enter | 値をクリップボードにコピー |
| Cmd+Enter | 変数名をコピー |
| Cmd+L | Large Typeで全文表示 |

## リリース方法

```bash
git tag v1.0.0
git push origin v1.0.0
```

GitHub Actionsが自動で`.alfredworkflow`を作成してリリースに添付。

## 動作要件

- Alfred 5 (Powerpack)
- Python 3

## ライセンス

MIT
