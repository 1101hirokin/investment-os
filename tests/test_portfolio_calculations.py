"""Tests for portfolio calculation functions."""

from decimal import Decimal

import pytest

from investment_os.portfolio.models import Holding, Portfolio
from investment_os.portfolio.calculations import total_market_value, asset_class_ratios


def _holding(asset_class: str, market_value: int, book_value: int = 0) -> Holding:
    return Holding(
        account_id="test-account",
        account_type="general",
        asset_class=asset_class,
        ticker_or_code="TEST",
        currency="JPY",
        quantity=Decimal("1"),
        book_value_jpy=Decimal(book_value),
        market_value_jpy=Decimal(market_value),
    )


class TestTotalMarketValue:
    def test_empty_portfolio(self):
        p = Portfolio()
        assert total_market_value(p) == Decimal("0")

    def test_holdings_only(self):
        p = Portfolio(holdings=[
            _holding("domestic_equity", 300_000),
            _holding("foreign_equity", 200_000),
        ])
        assert total_market_value(p) == Decimal("500000")

    def test_holdings_and_cash(self):
        p = Portfolio(
            holdings=[_holding("domestic_equity", 400_000)],
            cash_jpy=Decimal("100_000"),
        )
        assert total_market_value(p) == Decimal("500000")

    def test_cash_only(self):
        p = Portfolio(cash_jpy=Decimal("1_000_000"))
        assert total_market_value(p) == Decimal("1000000")


class TestAssetClassRatios:
    def test_empty_portfolio_returns_empty(self):
        assert asset_class_ratios(Portfolio()) == {}

    def test_single_asset_class(self):
        p = Portfolio(holdings=[_holding("domestic_equity", 1_000_000)])
        ratios = asset_class_ratios(p)
        assert ratios["domestic_equity"] == Decimal("1")

    def test_two_equal_asset_classes(self):
        p = Portfolio(holdings=[
            _holding("domestic_equity", 500_000),
            _holding("foreign_equity", 500_000),
        ])
        ratios = asset_class_ratios(p)
        assert ratios["domestic_equity"] == Decimal("0.5")
        assert ratios["foreign_equity"] == Decimal("0.5")

    def test_ratios_sum_to_one(self):
        p = Portfolio(holdings=[
            _holding("domestic_equity", 300_000),
            _holding("foreign_equity", 500_000),
            _holding("bond", 200_000),
        ])
        ratios = asset_class_ratios(p)
        total = sum(ratios.values())
        assert total == pytest.approx(Decimal("1"), rel=Decimal("1e-9"))

    def test_cash_affects_total_but_not_breakdown(self):
        p = Portfolio(
            holdings=[_holding("domestic_equity", 500_000)],
            cash_jpy=Decimal("500_000"),
        )
        ratios = asset_class_ratios(p)
        assert ratios["domestic_equity"] == Decimal("0.5")
