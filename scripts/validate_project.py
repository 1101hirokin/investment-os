#!/usr/bin/env python3
"""Validate that the Investment OS project structure is intact."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).parents[1]

REQUIRED_DIRS = [
    ".claude/agents",
    ".claude/skills",
    ".claude/skills/micro-fund-design",
    ".claude/skills/micro-fund-risk-gate",
    ".codex/agents",
    "config/pending",
    "templates",
    "schemas",
    "data/raw",
    "data/bronze",
    "data/silver",
    "data/gold",
    "data/evidence",
    "portfolio/imports",
    "portfolio/snapshots",
    "reports/daily",
    "reports/weekly",
    "reports/monthly",
    "reports/quarterly",
    "reports/proposals",
    "reports/decisions",
    "src/investment_os",
    "src/investment_os/micro_funds",
    "tests",
    "scripts",
    ".github/workflows",
]

REQUIRED_SCHEMAS = [
    "schemas/proposal.schema.json",
    "schemas/portfolio_snapshot.schema.json",
]

REQUIRED_TEMPLATES = [
    "templates/holdings.template.csv",
    "templates/transactions.template.csv",
    "templates/cash.template.csv",
    "templates/nisa_usage.template.csv",
    "templates/watchlist.template.csv",
    "templates/micro_funds.template.csv",
    "templates/micro_fund_holdings.template.csv",
    "templates/single_stock_watchlist.template.csv",
]

REQUIRED_CONFIGS = [
    "config/micro_fund_policy.example.yaml",
]


def check(condition: bool, message: str) -> bool:
    if condition:
        print(f"  OK  {message}")
    else:
        print(f"  NG  {message}", file=sys.stderr)
    return condition


def main() -> int:
    print("=== Investment OS: project structure validation ===\n")
    ok = True

    print("[1] Required directories")
    for d in REQUIRED_DIRS:
        ok &= check((ROOT / d).is_dir(), d)

    print("\n[2] JSON schemas")
    for s in REQUIRED_SCHEMAS:
        path = ROOT / s
        exists = path.is_file()
        if exists:
            try:
                json.loads(path.read_text(encoding="utf-8"))
                ok &= check(True, f"{s} (valid JSON)")
            except json.JSONDecodeError as e:
                ok &= check(False, f"{s} (invalid JSON: {e})")
        else:
            ok &= check(False, f"{s} (not found)")

    print("\n[3] CSV templates")
    for t in REQUIRED_TEMPLATES:
        ok &= check((ROOT / t).is_file(), t)

    print("\n[4] Config files")
    for c in REQUIRED_CONFIGS:
        ok &= check((ROOT / c).is_file(), c)

    print()
    if ok:
        print("All checks passed.")
        return 0
    else:
        print("Some checks failed. See errors above.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
