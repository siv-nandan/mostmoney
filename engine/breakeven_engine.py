from decimal import Decimal, ROUND_CEILING
from typing import Iterable

from engine.decision_engine import DecisionEngine
from engine.fixed_income.calculator import FDCalculator
from engine.fixed_income.models import (
    FDProduct,
    FDInvestment,
)
from engine.models import (
    BreakEvenResult,
    ChitDetails,
)


class BreakEvenEngine:
    """
    Calculates the minimum bid amount required today
    so that investing it in the best fixed-income product
    will at least match the benchmark wealth at chit maturity.
    """

    @staticmethod
    def calculate(
        chit: ChitDetails,
        products: Iterable[FDProduct],
    ) -> BreakEvenResult:

        # Remaining investment period
        remaining_months = (
            chit.total_months
            - chit.current_month
        )

        # Best available FD
        best_product = DecisionEngine.find_best_product(
            tenure_months=remaining_months,
            products=products,
        )

        # Growth factor for remaining duration
        growth_factor = FDCalculator.growth_factor(
            annual_rate=best_product.annual_rate,
            tenure_months=remaining_months,
            compounding=best_product.compounding,
        )

        # Foreman commission
        commission = (
            chit.total_chit_amount
            * chit.foreman_commission_percent
            / Decimal("100")
        )

        # Wealth if user waits till maturity
        benchmark_wealth = (
            chit.total_chit_amount
            - commission
        )

        # Minimum bid required today
        break_even_bid = (
            benchmark_wealth
            / growth_factor
        )

        # Round UP for safety
        break_even_bid = break_even_bid.quantize(
            Decimal("1"),
            rounding=ROUND_CEILING,
        )

        investment = FDInvestment(
            principal=break_even_bid,
            tenure_months=remaining_months,
        )

        investment_result = FDCalculator.calculate(
            investment,
            best_product,
        )

        return BreakEvenResult(
            benchmark_wealth=benchmark_wealth,
            break_even_bid=break_even_bid,
            remaining_months=remaining_months,
            growth_factor=growth_factor,
            selected_product=best_product,
            investment_result=investment_result,

        )