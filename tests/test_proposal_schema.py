"""Tests for proposal schema loading and basic validation."""

import json
from pathlib import Path

import pytest

SCHEMAS_DIR = Path(__file__).parents[1] / "schemas"


class TestSchemaFiles:
    def test_proposal_schema_is_valid_json(self):
        path = SCHEMAS_DIR / "proposal.schema.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        assert data["$schema"].startswith("https://json-schema.org")
        assert data["type"] == "object"

    def test_portfolio_snapshot_schema_is_valid_json(self):
        path = SCHEMAS_DIR / "portfolio_snapshot.schema.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        assert data["type"] == "object"
        assert "holdings" in data["properties"]

    def test_proposal_schema_has_required_fields(self):
        path = SCHEMAS_DIR / "proposal.schema.json"
        schema = json.loads(path.read_text(encoding="utf-8"))
        required = set(schema["required"])
        assert "proposal_id" in required
        assert "status" in required
        assert "proposal_type" in required


class TestRiskLimits:
    """Tests for generic risk limit checks."""

    def test_no_breach(self):
        from decimal import Decimal
        from investment_os.risk.limits import check_upper_limit

        result = check_upper_limit(Decimal("0.3"), Decimal("0.5"), "domestic_equity")
        assert result.breached is False

    def test_breach_when_equal(self):
        from decimal import Decimal
        from investment_os.risk.limits import check_upper_limit

        result = check_upper_limit(Decimal("0.5"), Decimal("0.5"), "domestic_equity")
        assert result.breached is False

    def test_breach_when_over(self):
        from decimal import Decimal
        from investment_os.risk.limits import check_upper_limit

        result = check_upper_limit(Decimal("0.6"), Decimal("0.5"), "domestic_equity")
        assert result.breached is True

    def test_check_limits_multiple(self):
        from decimal import Decimal
        from investment_os.risk.limits import check_limits

        ratios = {
            "domestic_equity": Decimal("0.4"),
            "foreign_equity": Decimal("0.3"),
        }
        limits = {
            "domestic_equity": Decimal("0.5"),
            "foreign_equity": Decimal("0.25"),
        }
        results = check_limits(ratios, limits)
        breaches = [r for r in results if r.breached]
        assert len(breaches) == 1
        assert breaches[0].label == "foreign_equity"
