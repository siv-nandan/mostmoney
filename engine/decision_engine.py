from decimal import Decimal
from typing import Iterable

from engine.fixed_income.calculator import FDCalculator
from engine.fixed_income.models import (
    FDInvestment,
    FDProduct,
    FDResult,
)


class DecisionEngine:
    """
    Selects the best guaranteed-return investment
    for a given investment amount and tenure.
    """

    @staticmethod
    def find_best_product(
        tenure_months: int,
        products: Iterable[FDProduct],
    ) -> FDProduct:
        """
        Returns the FD product that provides the
        highest growth factor for the given tenure.
        """

        best_product = None
        best_growth = Decimal("-1")

        for product in products:

            growth = FDCalculator.growth_factor(
                annual_rate=product.annual_rate,
                tenure_months=tenure_months,
                compounding=product.compounding,
            )

            if growth > best_growth:
                best_growth = growth
                best_product = product

        if best_product is None:
            raise ValueError(
                "No investment products available."
            )

        return best_product

    @staticmethod
    def find_best_investment(
        amount: Decimal,
        tenure_months: int,
        products: Iterable[FDProduct],
    ) -> FDResult:
        """
        Returns the FD result for the best available
        investment product.
        """

        best_product = DecisionEngine.find_best_product(
            tenure_months=tenure_months,
            products=products,
        )

        investment = FDInvestment(
            principal=amount,
            tenure_months=tenure_months,
        )

        return FDCalculator.calculate(
            investment,
            best_product,
        )