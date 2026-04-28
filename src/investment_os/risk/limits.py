"""Generic risk limit checks against configurable thresholds."""

from decimal import Decimal
from dataclasses import dataclass


@dataclass
class LimitBreachResult:
    breached: bool
    actual: Decimal
    limit: Decimal
    label: str

    def __str__(self) -> str:
        status = "BREACH" if self.breached else "OK"
        return f"[{status}] {self.label}: actual={self.actual:.4f}, limit={self.limit:.4f}"


def check_upper_limit(
    actual: Decimal,
    limit: Decimal,
    label: str = "",
) -> LimitBreachResult:
    """Return a LimitBreachResult indicating whether actual exceeds limit."""
    return LimitBreachResult(
        breached=actual > limit,
        actual=actual,
        limit=limit,
        label=label,
    )


def check_limits(
    ratios: dict[str, Decimal],
    limits: dict[str, Decimal],
) -> list[LimitBreachResult]:
    """Check multiple ratios against their corresponding limits.

    Keys present in ratios but absent in limits are ignored.
    """
    results = []
    for label, limit in limits.items():
        actual = ratios.get(label, Decimal("0"))
        results.append(check_upper_limit(actual, limit, label))
    return results
