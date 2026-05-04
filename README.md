# Investment OS

[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)

**個人用投資判断支援システム** — 判断を自動化するのではなく、判断材料・検証・記録を標準化するための基盤。

> **免責事項 / Disclaimer**: このシステムは投資助言・金融商品取引サービスではありません。
> 売買推奨・利益保証・相場予測は行いません。すべての投資判断はご自身の責任で行ってください。
> → 詳細: [DISCLAIMER.md](DISCLAIMER.md)

---

## 目的と非目的

### 目的
- 保有資産の現状を定期的に可視化・正規化する
- 個別銘柄・テーマ投資・マイクロファンドを中心に、投資判断材料を整理・検証・記録する
- リバランス候補・売却候補・資金配分候補を定量的に整理する
- 反対意見・リスク評価・エビデンスを記録し、判断品質を高める
- 判断履歴を蓄積し、次回レビューに反映する

### 非目的（このシステムが行わないこと）
- 自動売買・発注の実行
- 証券口座 API への書き込み・注文連携
- 投資助言・銘柄推奨の自動生成・第三者への提供
- 判断の代替（最終判断は常に人間が行う）

> **原則**: Investment OS は「何を買うべきか」を教えるシステムではない。
> 「自分が決めるべき問いを正しく立て、材料を揃え、記録する」ための仕組みである。

---

## 個別銘柄・テーマ投資・マイクロファンド

Investment OS は、インデックス投資だけでなく、個別銘柄・テーマ投資・ユーザー定義マイクロファンドを中核として扱えるよう設計します。

**マイクロファンド**とは、特定の投資テーマや仮説に基づいて、複数の個別銘柄を小さなポートフォリオとして管理する単位です。「銘柄の寄せ集め」ではなく、テーマ・投資仮説・組入銘柄・組入理由・目標比率・上限比率・見直し頻度・売却条件・投資仮説の破綻条件を明示して管理します。

Investment OS は、マイクロファンドの作成・見直し・縮小・解消の**候補**を生成できます。ただし、それらは売買指示ではなく、人間が判断するための材料です。人間の承認なしには実行しません。

### 個別銘柄・テーマ投資に関する安全原則

個別銘柄・テーマ投資はインデックス投資より高いリスクを伴うため、以下のチェックを**必須**とします。

- **反対意見レビュー** — 価格上昇の後追いやストーリー先行を防ぐ
- **集中リスク確認** — 単一銘柄・セクター・地域への過度な集中を検出する
- **流動性確認** — 売却できない水準の低流動性銘柄を排除する
- **バリュエーション確認** — 定性的なストーリーだけで意思決定しない
- **投資仮説の破綻条件の定義** — 「何が起きたら手放すか」を事前に定める

初期バージョンでは、自動生成された提案はすべて「候補」であり、売買指示ではありません。

---

## マイクロファンドのライフサイクル

```
1.  テーマ・投資仮説の定義
2.  投資対象ユニバースの設定
3.  候補銘柄の調査
4.  財務・事業・バリュエーション・流動性の確認
5.  銘柄間の役割整理
6.  組入比率案の作成
7.  既存ポートフォリオとの合成評価
8.  集中リスク・相関・通貨・地域・業種偏りの確認
9.  反対意見レビュー
10. 投資仮説の破綻条件の定義
11. 人間による承認・却下・保留
12. 定期レビュー
13. 入替・縮小・解消判断の記録
```

---

## 想定ライフサイクル

```
1.  投資方針・制約の定義        → investment_policy.md, risk_limits.md 等を人間が作成
2.  データ収集                  → 証券会社 CSV 等を data/raw/ に配置（手動）
3.  保有資産の正規化            → ingest / normalize モジュールで整形
4.  ポートフォリオ現状分析      → portfolio-state-analyst subagent
5.  市場・商品・リスク調査      → market-regime-researcher / fund-product-screener subagent
6.  売買候補・保留候補の生成    → strategy-reviewer / tax-nisa-planner subagent
7.  定量評価                    → risk-officer subagent + risk/limits.py
8.  反対意見レビュー            → devils-advocate subagent
9.  提案書生成                  → proposal-writer subagent → reports/proposals/
10. 人間による承認・却下・保留  → reports/decisions/ に記録
11. 判断履歴の保存              → audit-logger subagent
12. 次回レビューへの反映        → proposals/validation.py でスキーマ検証
```

---

## 将来作成予定: Claude Code Subagents

| Subagent | 役割 |
|---|---|
| `portfolio-state-analyst` | 保有資産の現状分析・可視化 |
| `market-regime-researcher` | 市場環境・マクロ状況のリサーチ |
| `fund-product-screener` | ファンド・商品のスクリーニング |
| `risk-officer` | リスク限度額チェック・リスク評価 |
| `tax-nisa-planner` | 税務・NISA 枠活用の整理 |
| `strategy-reviewer` | 投資戦略・方針との整合性確認 |
| `devils-advocate` | 提案への反対意見・弱点指摘 |
| `proposal-writer` | 売買候補・リバランス提案書の生成 |
| `audit-logger` | 判断履歴・エビデンスの記録 |
| `single-stock-researcher` | 個別銘柄の事業・財務・競合のリサーチ |
| `micro-fund-architect` | マイクロファンドの設計・組入比率案の生成 |
| `factor-exposure-analyst` | ポートフォリオのファクターエクスポージャー分析 |
| `valuation-checker` | 個別銘柄・ファンドのバリュエーション確認 |
| `liquidity-risk-checker` | 個別銘柄の流動性リスク確認 |
| `concentration-risk-checker` | 銘柄・セクター・地域の集中リスク確認 |
| `thesis-break-monitor` | 投資仮説の破綻条件の監視・アラート |

> Agent 定義ファイル（`.claude/agents/`）は、投資方針書が完成してから作成する。

---

## 将来作成予定: Claude Code Skills

| Skill | 役割 |
|---|---|
| `portfolio-review` | 保有資産の定期レビュー実行 |
| `fund-screening` | ファンド・商品の比較スクリーニング |
| `sell-decision-review` | 売却候補の多角的検討 |
| `rebalance-proposal` | リバランス提案の生成・検証 |
| `evidence-check` | エビデンスの確認・記録 |
| `risk-gate` | 提案のリスクゲートチェック |
| `investment-memo` | 判断メモ・投資記録の作成 |
| `single-stock-review` | 個別銘柄の多角的レビュー（財務・仮説・反論）|
| `micro-fund-design` | マイクロファンドの設計・仮説定義・組入案の作成 |
| `micro-fund-risk-gate` | マイクロファンド提案の必須リスクゲートチェック |
| `thesis-break-review` | 投資仮説の破綻条件レビューと見直し判断 |
| `position-sizing` | 組入比率・上限比率の算出と集中度確認 |

> Skill 定義ファイル（`.claude/skills/**/SKILL.md`）は、投資方針書と運用手順が固まってから作成する。

---

## 将来、人間が丁寧に作るべき文書

これらは AI に自動生成させてはならない。自分の価値観・状況・経験をもとに、人間が作成する。

| ファイル | 内容 |
|---|---|
| `investment_policy.md` | 投資方針・基本理念・時間軸 |
| `investor_profile.md` | 個人プロフィール・資産状況・目標 |
| `risk_limits.md` | リスク限度額・集中度上限・損失許容ライン |
| `asset_class_policy.md` | 資産クラス別の配分方針と上下限 |
| `product_universe_policy.md` | 投資対象・対象外の基準 |
| `rebalancing_policy.md` | リバランスの判断基準・頻度・閾値 |
| `sell_discipline.md` | 売却判断の基準・プロセス |
| `tax_and_nisa_policy.md` | 税務・NISA 活用の方針 |
| `evidence_standard.md` | エビデンスの品質基準・引用ルール |
| `decision_log_policy.md` | 判断記録の書き方・保存ルール |
| `micro_fund_policy.md` | マイクロファンドの設計原則・制約・運用ルール |
| `single_stock_policy.md` | 個別銘柄投資の判断基準・調査プロセス・売却規律 |
| `thesis_management_policy.md` | 投資仮説の管理・破綻条件の定義と見直しプロセス |

---

## ディレクトリ構成

```
investment-os/
├── README.md
├── pyproject.toml
├── .gitignore
│
├── .claude/
│   ├── agents/          # Claude Code subagent 定義（将来作成）
│   └── skills/          # Claude Code skill 定義（将来作成）
│       ├── portfolio-review/
│       ├── fund-screening/
│       ├── sell-decision-review/
│       ├── rebalance-proposal/
│       ├── evidence-check/
│       ├── risk-gate/
│       ├── investment-memo/
│       ├── single-stock-review/
│       ├── micro-fund-design/
│       ├── micro-fund-risk-gate/
│       ├── thesis-break-review/
│       └── position-sizing/
│
├── .codex/
│   └── agents/          # Codex agent 定義（将来作成）
│
├── config/
│   └── pending/         # 設定ファイルの草案・保留中
│
├── templates/           # データ入力テンプレート（ヘッダーのみ）
│   ├── holdings.template.csv
│   ├── transactions.template.csv
│   ├── cash.template.csv
│   ├── nisa_usage.template.csv
│   └── watchlist.template.csv
│
├── schemas/             # 提案・スナップショットの JSON Schema
│   ├── proposal.schema.json
│   └── portfolio_snapshot.schema.json
│
├── data/
│   ├── raw/             # 証券会社からのダウンロードデータ（原本）
│   ├── bronze/          # 取り込み後・正規化前
│   ├── silver/          # 正規化済み・クリーニング済み
│   ├── gold/            # 分析用・集計済み
│   └── evidence/        # 判断根拠・リサーチ記録
│
├── portfolio/
│   ├── imports/         # インポート前のデータステージング
│   └── snapshots/       # 定期スナップショット
│
├── reports/
│   ├── daily/
│   ├── weekly/
│   ├── monthly/
│   ├── quarterly/
│   ├── proposals/       # 提案書（人間承認前）
│   └── decisions/       # 承認・却下・保留の記録
│
├── src/investment_os/   # Python ソースコード
│   ├── ingest/          # データ取り込み
│   ├── normalize/       # 正規化・クリーニング
│   ├── portfolio/       # ポートフォリオモデル・計算
│   ├── risk/            # リスク限度チェック
│   ├── proposals/       # 提案バリデーション
│   ├── reports/         # レポート生成
│   ├── micro_funds/     # マイクロファンド管理（モデル・計算・バリデーション）
│   └── utils/           # ユーティリティ
│
├── tests/               # テストスイート
├── scripts/             # 運用スクリプト
└── .github/workflows/   # GitHub Actions（手動実行のみ）
```

---

## 将来予定の外部連携（現時点では未実装）

以下は将来的な拡張として検討中。実装前に安全性・プライバシーを十分に評価する。

- 証券会社 CSV の自動取得（読み取りのみ）
- 市場データ API の参照（読み取りのみ）
- 定期実行（GitHub Actions scheduled / cron）

---

## セットアップと確認コマンド

[devbox](https://www.jetify.com/devbox) を使用します（Nix ベースの再現可能な開発環境）。

```bash
# devbox のインストール（未インストールの場合）
curl -fsSL https://get.jetify.com/devbox | bash

# devbox シェルに入る（Python 3.12 + uv が自動セットアップされます）
devbox shell

# ---- 以下は devbox shell 内、または devbox run <script> で実行 ----

# 初回セットアップ（venv 作成 + 依存インストール）
devbox run setup

# プロジェクト構造の検証
devbox run validate

# テストの実行
devbox run test

# 構造検証 + テストをまとめて実行
devbox run check
```

`devbox shell` に入ると `init_hook` が自動実行され、`.venv` の作成とパッケージインストールが行われます。

---

## 安全原則

1. **読み取り専用** — 証券口座への書き込み・発注は行わない
2. **人間が最終判断** — システムは提案を生成するだけ。承認は人間が行う
3. **エビデンスの明示** — 提案には必ず根拠・前提・不確実性を含める
4. **判断履歴の保存** — 承認・却下・保留とその理由を記録する
5. **方針ドリフトの防止** — 判断が投資方針書から逸脱しないかを定期確認する
6. **個人情報の保護** — 実データは `.gitignore` で管理し、リポジトリに含めない

---

## ライセンス・免責

- ライセンス: [Apache 2.0](LICENSE)
- 免責事項: [DISCLAIMER.md](DISCLAIMER.md)
- 貢献ガイド: [CONTRIBUTING.md](CONTRIBUTING.md)
