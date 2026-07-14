from decimal import Decimal

from engine.breakeven_engine import BreakEvenEngine
from engine.models import ChitDetails
from engine.fixed_income.models import (
    FDProduct,
    CompoundingFrequency,
)


def test_10_lakh_chit_10_percent_fd():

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

    assert result.break_even_bid == Decimal("863637")