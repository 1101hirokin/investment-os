# portfolio/

このディレクトリには個人のポートフォリオデータを配置します。

**実データはここに配置しますが、`.gitignore` によりリポジトリには含まれません。**

- `imports/` — 証券会社からエクスポートした CSV 等を配置（未処理）
- `snapshots/` — `scripts/validate_project.py` 等が生成するスナップショット JSON

**警告**: 実際の保有銘柄・口座残高・取引履歴をこのディレクトリに配置する場合、
絶対に `git add` や `git commit` しないでください。
