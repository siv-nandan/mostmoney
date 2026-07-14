from decimal import Decimal

from .exceptions import StrategyNotFoundError
from .models import (
    FDInvestment,
    FDProduct,
    FDResult,
    CompoundingFrequency,
)
from .rounding import money
from .strategies import STRATEGIES
from .validator import FDValidator


class FDCalculator:

    @staticmethod
    def calculate(
        investment: FDInvestment,
        product: FDProduct,
    ) -> FDResult:

        FDValidator.validate(
            investment,
            product,
        )

        principal = investment.principal

        annual_rate = (
            product.annual_rate
            / Decimal("100")
        )

        years = (
            Decimal(investment.tenure_months)
            / Decimal("12")
        )

        strategy = STRATEGIES.get(
            product.compounding
        )

        if strategy is None:
            raise StrategyNotFoundError(
                f"No strategy found for {product.compounding}"
            )

        maturity = strategy.calculate(
            principal,
            annual_rate,
            years,
        )

        maturity = money(maturity)

        interest = money(
            maturity - principal
        )

        return FDResult(
            principal=principal,
            interest_earned=interest,
            maturity_amount=maturity,
            annual_rate=product.annual_rate,
            tenure_months=investment.tenure_months,
            bank_name=product.bank_name,
        )
   
    
    @staticmethod
    def growth_factor(
        annual_rate: Decimal,
        tenure_months: int,
        compounding: CompoundingFrequency,
    ) -> Decimal:

        annual_rate = annual_rate / Decimal("100")
        years = Decimal(tenure_months) / Decimal("12")

        strategy = STRATEGIES.get(compounding)

        if strategy is None:
            raise StrategyNotFoundError(
                f"No strategy found for {compounding}"
            )

        return strategy.calculate(
            principal=Decimal("1"),
            annual_rate=annual_rate,
            years=years,
        )