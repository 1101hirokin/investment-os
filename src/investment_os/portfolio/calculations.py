"""Portfolio calculations: totals and breakdowns."""

from decimal import Decimal

from .models import Portfolio


def total_market_value(portfolio: Portfolio) -> Decimal:
    """Return total market value of all holdings plus cash."""
    holdings_total = sum(
        h.market_value_jpy for h in portfolio.holdings
    )
    return Decimal(holdings_total) + portfolio.cash_jpy


def asset_class_ratios(portfolio: Portfolio) -> dict[str, Decimal]:
    """Return ratio of each asset class relative to total market value.

    Returns an empty dict if total is zero.
    """
    total = total_market_value(portfolio)
    if total == 0:
        return {}

    breakdown: dict[str, Decimal] = {}
    for holding in portfolio.holdings:
        ac = holding.asset_class
        breakdown[ac] = breakdown.get(ac, Decimal("0")) + holding.market_value_jpy

    return {ac: value / total for ac, value in breakdown.items()}
