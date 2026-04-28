"""Portfolio data models."""

from dataclasses import dataclass, field
from decimal import Decimal


@dataclass
class Holding:
    """A single holding within an account."""

    account_id: str
    account_type: str
    asset_class: str
    ticker_or_code: str
    currency: str
    quantity: Decimal
    book_value_jpy: Decimal
    market_value_jpy: Decimal

    @property
    def unrealized_gain_jpy(self) -> Decimal:
        return self.market_value_jpy - self.book_value_jpy


@dataclass
class Portfolio:
    """Collection of holdings representing the full portfolio."""

    holdings: list[Holding] = field(default_factory=list)
    cash_jpy: Decimal = Decimal("0")
