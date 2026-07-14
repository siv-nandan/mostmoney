from decimal import Decimal
from typing import Iterable

from engine.models import (
    SimulationInput,
    SimulationResult,
)

from engine.decision_engine import DecisionEngine

from engine.fixed_income.models import FDProduct


class Simulator:

    @staticmethod
    def simulate(
        simulation: SimulationInput,
        products: Iterable[FDProduct],
    ) -> SimulationResult:

        remaining_months = (
            simulation.chit.total_months
            - simulation.chit.current_month
        )

        amount_received = simulation.bid_amount

        best_investment = (
            DecisionEngine.find_best_investment(
                amount=amount_received,
                tenure_months=remaining_months,
                products=products,
            )
        )

        return SimulationResult(
            bid_amount=simulation.bid_amount,
            amount_received=amount_received,
            remaining_months=remaining_months,
            investment_result=best_investment,
            maturity_value=best_investment.maturity_amount,
        )