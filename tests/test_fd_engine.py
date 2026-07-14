from decimal import Decimal

from engine.fixed_income.calculator import FDCalculator
from engine.fixed_income.models import (
    FDInvestment,
    FDProduct,
    CompoundingFrequency,
)


def test_quarterly_fd():

    product = FDProduct(
        bank_name="SBI",
        annual_rate=Decimal("7.25"),
        minimum_deposit=Decimal("1000"),
        minimum_months=7,
        maximum_months=120,
        compounding=CompoundingFrequency.QUARTERLY,
    )

    investment = FDInvestment(
        principal=Decimal("100000"),
        tenure_months=12,
    )

    result = FDCalculator.calculate(
        investment,
        product,
    )

    assert result.maturity_amount == Decimal("107449.50")