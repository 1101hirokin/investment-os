# Contributing

## 安全上の注意

Investment OS は **投資助言サービスではありません**。自動売買・発注連携・銘柄推奨は非目標です。
詳細は [DISCLAIMER.md](DISCLAIMER.md) を参照してください。

PR・Issue・コードに以下を含めないでください。

- 実際の保有銘柄・口座残高・取引履歴
- 証券会社 CSV、スクリーンショット
- API キー・認証トークン・パスワード
- 特定銘柄の売買推奨・断定的な相場予測

## 開発手順

```bash
# devbox のインストール（未インストールの場合）
curl -fsSL https://get.jetify.com/devbox | bash

# devbox シェルに入る（Python 3.12 + uv が自動セットアップされます）
devbox shell

# 構造検証
devbox run validate

# テスト
devbox run test
```

## ライセンス

このリポジトリへの貢献は [Apache License 2.0](LICENSE) でライセンスされます。
