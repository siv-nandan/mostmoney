from abc import ABC, abstractmethod
from decimal import Decimal

from .models import CompoundingFrequency


class CompoundingStrategy(ABC):

        @abstractmethod
        def calculate(
            self,
            principal: Decimal,
            annual_rate: Decimal,
            years: Decimal,
        ) -> Decimal:
            pass

        def growth_factor(
            self,
            annual_rate: Decimal,
            years: Decimal,
        ) -> Decimal:
            """
            Returns the growth multiplier for ₹1.
            Example:
                1.074495 means ₹1 becomes ₹1.074495.
            """
            return self.calculate(
                principal=Decimal("1"),
                annual_rate=annual_rate,
                years=years,
            )

class SimpleInterestStrategy(CompoundingStrategy):

    def calculate(
        self,
        principal,
        annual_rate,
        years,
    ):

        return principal * (
            Decimal("1")
            + annual_rate * years
        )


class CompoundInterestStrategy(CompoundingStrategy):

    def __init__(self, frequency: int):
        self.frequency = Decimal(frequency)

    def calculate(
        self,
        principal,
        annual_rate,
        years,
    ):

        return principal * (
            Decimal("1")
            + annual_rate / self.frequency
        ) ** (self.frequency * years)


STRATEGIES = {
    CompoundingFrequency.SIMPLE:
        SimpleInterestStrategy(),

    CompoundingFrequency.MONTHLY:
        CompoundInterestStrategy(12),

    CompoundingFrequency.QUARTERLY:
        CompoundInterestStrategy(4),

    CompoundingFrequency.HALF_YEARLY:
        CompoundInterestStrategy(2),

    CompoundingFrequency.YEARLY:
        CompoundInterestStrategy(1),
}