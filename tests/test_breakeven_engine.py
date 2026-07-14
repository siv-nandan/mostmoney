from decimal import Decimal

from engine.breakeven_engine import BreakEvenEngine
from engine.models import ChitDetails

from engine.fixed_income.models import (
    FDProduct,
    CompoundingFrequency,
)


def test_break_even():

    chit = ChitDetails(
        total_chit_amount=Decimal("1000000"),
        total_months=24,
        current_month=12,
        foreman_commission_percent=Decimal("5"),
        minimum_bid=Decimal("700000"),
        maximum_bid=Decimal("1000000"),
    )

    banks = [

        FDProduct(
            bank_name="Demo Bank",
            annual_rate=Decimal("10"),
            minimum_deposit=Decimal("1000"),
            minimum_months=1,
            maximum_months=120,
            compounding=CompoundingFrequency.YEARLY,
        )

    ]

    result = BreakEvenEngine.calculate(
        chit,
        banks,
    )

    assert result.benchmark_wealth == Decimal("950000")
    assert result.break_even_bid == Decimal("863637")
    assert result.recommended_product.bank_name == "Demo Bank"