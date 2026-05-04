"""Validation rules for micro fund proposals."""

from decimal import Decimal

from .calculations import max_single_holding_weight, total_target_weight
from .models import MicroFund

REQUIRED_CHECKS = frozenset([
    "thesis",
    "business_quality",
    "financials",
    "valuation",
    "liquidity",
    "concentration",
    "correlation",
    "downside_scenario",
    "counterargument",
    "thesis_break_conditions",
])


def validate_total_weight(fund: MicroFund, limit: Decimal = Decimal("1")) -> list[str]:
    """Return errors if the sum of target weights exceeds the given limit."""
    total = total_target_weight(fund)
    if total > limit:
        return [f"holdings target_weight sum {total} exceeds limit {limit}"]
    return []


def validate_max_single_weight(fund: MicroFund, limit: Decimal) -> list[str]:
    """Return errors if any single holding's target weight exceeds the limit."""
    largest = max_single_holding_weight(fund)
    if largest > limit:
        return [f"single holding target_weight {largest} exceeds limit {limit}"]
    return []


def validate_required_checks(completed_checks: set[str]) -> list[str]:
    """Return errors for any required check items that are missing."""
    missing = REQUIRED_CHECKS - completed_checks
    if missing:
        return [f"missing required checks: {sorted(missing)}"]
    return []
