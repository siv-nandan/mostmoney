from dataclasses import dataclass
from decimal import Decimal

from engine.fixed_income.models import FDResult


from engine.fixed_income.models import FDProduct

@dataclass(frozen=True)
class ChitDetails:
    """
    Represents a user's current chit auction.
    """

    total_chit_amount: Decimal
    total_months: int
    current_month: int
    foreman_commission_percent: Decimal
    minimum_bid: Decimal
    maximum_bid: Decimal

    expected_average_dividend: Decimal = Decimal("0.00")


@dataclass(frozen=True)
class SimulationInput:
    """
    Represents one simulation scenario.

    Example:
    'What happens if I win today's auction at ₹8,40,000?'
    """

    chit: ChitDetails

    bid_amount: Decimal


@dataclass(frozen=True)
class SimulationResult:
    """
    Final output of one simulation.
    """

    bid_amount: Decimal

    amount_received: Decimal

    remaining_months: int

    investment_result: FDResult

    maturity_value: Decimal

@dataclass(frozen=True)
class BreakEvenResult:

    target_wealth: Decimal

    break_even_bid: Decimal

    remaining_months: int

    growth_factor: Decimal

    selected_product: FDProduct

    investment_result: FDResult

@dataclass(frozen=True)
class StrategyRecommendation:

    strategy_name: str

    suggested_bid: Decimal

    expected_maturity: Decimal

    extra_wealth: Decimal

    description: str     


@dataclass(frozen=True)
class AuctionRecommendation:
    """
    Final recommendation shown to the user.
    """

    break_even_bid: Decimal

    recommended_bid: Decimal

    expected_maturity: Decimal

    benchmark_wealth: Decimal

    surplus: Decimal

    remaining_months: int

    selected_product: FDProduct


    recommendation: str    