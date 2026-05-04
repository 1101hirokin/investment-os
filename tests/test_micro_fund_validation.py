"""Tests for micro fund validation functions and proposal schema constraints."""

import json
from decimal import Decimal
from pathlib import Path

import pytest

from investment_os.micro_funds.models import MicroFund, MicroFundHolding
from investment_os.micro_funds.validation import (
    REQUIRED_CHECKS,
    validate_max_single_weight,
    validate_required_checks,
    validate_total_weight,
)

ROOT = Path(__file__).parents[1]


def _holding(holding_id: str, target_weight: str, max_weight: str = "0.5") -> MicroFundHolding:
    return MicroFundHolding(
        holding_id=holding_id,
        product_name=f"Product {holding_id}",
        ticker_or_code=holding_id,
        currency="USD",
        sector="tech",
        region="us",
        role_in_micro_fund="core",
        target_weight=Decimal(target_weight),
        max_weight=Decimal(max_weight),
        thesis="test thesis",
        thesis_break_condition="test break condition",
    )


def _fund(holdings: list[MicroFundHolding]) -> MicroFund:
    return MicroFund(
        micro_fund_id="MF-TEST",
        name="Test Fund",
        theme="test theme",
        thesis="test thesis",
        target_weight=Decimal("0.2"),
        max_weight=Decimal("0.3"),
        review_frequency="monthly",
        rebalance_frequency="quarterly",
        holdings=holdings,
    )


class TestValidateTotalWeight:
    def test_within_limit_passes(self):
        fund = _fund([_holding("A", "0.5"), _holding("B", "0.5")])
        assert validate_total_weight(fund) == []

    def test_exactly_at_limit_passes(self):
        fund = _fund([_holding("A", "0.5"), _holding("B", "0.5")])
        assert validate_total_weight(fund, limit=Decimal("1.0")) == []

    def test_exceeds_limit_returns_error(self):
        fund = _fund([_holding("A", "0.6"), _holding("B", "0.6")])
        errors = validate_total_weight(fund)
        assert len(errors) == 1
        assert "exceeds limit" in errors[0]

    def test_custom_limit(self):
        fund = _fund([_holding("A", "0.4"), _holding("B", "0.4")])
        errors = validate_total_weight(fund, limit=Decimal("0.7"))
        assert len(errors) == 1

    def test_empty_fund_passes(self):
        assert validate_total_weight(_fund([])) == []


class TestValidateMaxSingleWeight:
    def test_within_limit_passes(self):
        fund = _fund([_holding("A", "0.3"), _holding("B", "0.3")])
        assert validate_max_single_weight(fund, limit=Decimal("0.5")) == []

    def test_exactly_at_limit_passes(self):
        fund = _fund([_holding("A", "0.5")])
        assert validate_max_single_weight(fund, limit=Decimal("0.5")) == []

    def test_exceeds_limit_returns_error(self):
        fund = _fund([_holding("A", "0.6"), _holding("B", "0.2")])
        errors = validate_max_single_weight(fund, limit=Decimal("0.5"))
        assert len(errors) == 1
        assert "exceeds limit" in errors[0]


class TestValidateRequiredChecks:
    def test_all_checks_present_passes(self):
        assert validate_required_checks(set(REQUIRED_CHECKS)) == []

    def test_missing_check_returns_error(self):
        incomplete = set(REQUIRED_CHECKS) - {"thesis"}
        errors = validate_required_checks(incomplete)
        assert len(errors) == 1
        assert "thesis" in errors[0]

    def test_empty_checks_returns_error(self):
        errors = validate_required_checks(set())
        assert len(errors) == 1
        assert "missing required checks" in errors[0]

    def test_extra_checks_are_ignored(self):
        all_plus_extra = set(REQUIRED_CHECKS) | {"extra_custom_check"}
        assert validate_required_checks(all_plus_extra) == []


class TestProposalSchemaExecutionAllowed:
    """Verify that execution_allowed=false is enforced in the proposal schema."""

    def test_schema_loads_as_valid_json(self):
        schema_path = ROOT / "schemas" / "proposal.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        assert schema["$id"] == "proposal.schema.json"

    def test_execution_allowed_const_is_false(self):
        schema_path = ROOT / "schemas" / "proposal.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        micro_fund_props = schema["properties"]["micro_fund"]["properties"]
        exec_allowed = micro_fund_props["execution_allowed"]
        assert exec_allowed.get("const") is False, (
            "execution_allowed must have const: false to prohibit automated execution"
        )

    def test_human_approval_required_const_is_true(self):
        schema_path = ROOT / "schemas" / "proposal.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        micro_fund_props = schema["properties"]["micro_fund"]["properties"]
        approval = micro_fund_props["human_approval_required"]
        assert approval.get("const") is True
