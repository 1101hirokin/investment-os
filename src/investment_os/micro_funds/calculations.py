"""Calculations for micro fund composition and exposure."""

from decimal import Decimal

from .models import MicroFund


def total_target_weight(fund: MicroFund) -> Decimal:
    """Return the sum of target weights across all holdings in the fund."""
    return sum((h.target_weight for h in fund.holdings), Decimal("0"))


def max_single_holding_weight(fund: MicroFund) -> Decimal:
    """Return the largest target weight among all holdings in the fund."""
    if not fund.holdings:
        return Decimal("0")
    return max(h.target_weight for h in fund.holdings)


def sector_weights(fund: MicroFund) -> dict[str, Decimal]:
    """Return total target weight per sector across all holdings."""
    result: dict[str, Decimal] = {}
    for holding in fund.holdings:
        result[holding.sector] = result.get(holding.sector, Decimal("0")) + holding.target_weight
    return result


def region_weights(fund: MicroFund) -> dict[str, Decimal]:
    """Return total target weight per region across all holdings."""
    result: dict[str, Decimal] = {}
    for holding in fund.holdings:
        result[holding.region] = result.get(holding.region, Decimal("0")) + holding.target_weight
    return result
