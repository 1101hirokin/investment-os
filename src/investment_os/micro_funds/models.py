"""Data models for micro funds and their holdings."""

from dataclasses import dataclass, field
from decimal import Decimal


@dataclass
class MicroFundHolding:
    """A single holding within a micro fund."""

    holding_id: str
    product_name: str
    ticker_or_code: str
    currency: str
    sector: str
    region: str
    role_in_micro_fund: str
    target_weight: Decimal
    max_weight: Decimal
    thesis: str
    thesis_break_condition: str
    notes: str = ""


@dataclass
class MicroFund:
    """A named, thesis-driven basket of individual holdings."""

    micro_fund_id: str
    name: str
    theme: str
    thesis: str
    target_weight: Decimal
    max_weight: Decimal
    review_frequency: str
    rebalance_frequency: str
    holdings: list[MicroFundHolding] = field(default_factory=list)
    thesis_break_conditions: list[str] = field(default_factory=list)
    notes: str = ""
