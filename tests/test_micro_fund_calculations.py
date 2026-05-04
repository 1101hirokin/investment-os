"""Tests for micro fund calculation functions."""

from decimal import Decimal

import pytest

from investment_os.micro_funds.models import MicroFund, MicroFundHolding
from investment_os.micro_funds.calculations import (
    max_single_holding_weight,
    region_weights,
    sector_weights,
    total_target_weight,
)


def _holding(
    holding_id: str,
    target_weight: str,
    sector: str = "tech",
    region: str = "us",
) -> MicroFundHolding:
    return MicroFundHolding(
        holding_id=holding_id,
        product_name=f"Product {holding_id}",
        ticker_or_code=holding_id,
        currency="USD",
        sector=sector,
        region=region,
        role_in_micro_fund="core",
        target_weight=Decimal(target_weight),
        max_weight=Decimal("0.5"),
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


class TestTotalTargetWeight:
    def test_empty_fund(self):
        assert total_target_weight(_fund([])) == Decimal("0")

    def test_single_holding(self):
        fund = _fund([_holding("A", "0.4")])
        assert total_target_weight(fund) == Decimal("0.4")

    def test_multiple_holdings(self):
        fund = _fund([
            _holding("A", "0.3"),
            _holding("B", "0.4"),
            _holding("C", "0.3"),
        ])
        assert total_target_weight(fund) == Decimal("1.0")

    def test_fractional_weights(self):
        fund = _fund([
            _holding("A", "0.333"),
            _holding("B", "0.333"),
            _holding("C", "0.334"),
        ])
        assert total_target_weight(fund) == Decimal("1.000")


class TestMaxSingleHoldingWeight:
    def test_empty_fund_returns_zero(self):
        assert max_single_holding_weight(_fund([])) == Decimal("0")

    def test_single_holding(self):
        fund = _fund([_holding("A", "0.6")])
        assert max_single_holding_weight(fund) == Decimal("0.6")

    def test_largest_is_returned(self):
        fund = _fund([
            _holding("A", "0.2"),
            _holding("B", "0.5"),
            _holding("C", "0.3"),
        ])
        assert max_single_holding_weight(fund) == Decimal("0.5")

    def test_equal_weights(self):
        fund = _fund([_holding("A", "0.25"), _holding("B", "0.25")])
        assert max_single_holding_weight(fund) == Decimal("0.25")


class TestSectorWeights:
    def test_empty_fund(self):
        assert sector_weights(_fund([])) == {}

    def test_single_sector(self):
        fund = _fund([
            _holding("A", "0.4", sector="tech"),
            _holding("B", "0.6", sector="tech"),
        ])
        result = sector_weights(fund)
        assert result == {"tech": Decimal("1.0")}

    def test_multiple_sectors(self):
        fund = _fund([
            _holding("A", "0.4", sector="tech"),
            _holding("B", "0.3", sector="healthcare"),
            _holding("C", "0.3", sector="tech"),
        ])
        result = sector_weights(fund)
        assert result["tech"] == Decimal("0.7")
        assert result["healthcare"] == Decimal("0.3")


class TestRegionWeights:
    def test_empty_fund(self):
        assert region_weights(_fund([])) == {}

    def test_single_region(self):
        fund = _fund([
            _holding("A", "0.5", region="us"),
            _holding("B", "0.5", region="us"),
        ])
        result = region_weights(fund)
        assert result == {"us": Decimal("1.0")}

    def test_multiple_regions(self):
        fund = _fund([
            _holding("A", "0.5", region="us"),
            _holding("B", "0.3", region="jp"),
            _holding("C", "0.2", region="eu"),
        ])
        result = region_weights(fund)
        assert result["us"] == Decimal("0.5")
        assert result["jp"] == Decimal("0.3")
        assert result["eu"] == Decimal("0.2")
