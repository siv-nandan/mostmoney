from decimal import Decimal

from engine.decision_engine import DecisionEngine

from engine.fixed_income.models import (
    FDProduct,
    CompoundingFrequency,
)


def test_best_fd():

    banks = [

        FDProduct(
            bank_name="SBI",
            annual_rate=Decimal("7.0"),
            minimum_deposit=Decimal("1000"),
            minimum_months=1,
            maximum_months=120,
            compounding=CompoundingFrequency.QUARTERLY,
        ),

        FDProduct(
            bank_name="HDFC",
            annual_rate=Decimal("7.3"),
            minimum_deposit=Decimal("1000"),
            minimum_months=1,
            maximum_months=120,
            compounding=CompoundingFrequency.QUARTERLY,
        ),

        FDProduct(
            bank_name="ICICI",
            annual_rate=Decimal("7.1"),
            minimum_deposit=Decimal("1000"),
            minimum_months=1,
            maximum_months=120,
            compounding=CompoundingFrequency.QUARTERLY,
        ),

    ]

    result = DecisionEngine.find_best_investment(
        amount=Decimal("100000"),
        tenure_months=12,
        products=banks,
    )

    assert result.bank_name == "HDFC"

def test_best_product():

    banks = [

        FDProduct(
            bank_name="SBI",
            annual_rate=Decimal("7.0"),
            minimum_deposit=Decimal("1000"),
            minimum_months=1,
            maximum_months=120,
            compounding=CompoundingFrequency.QUARTERLY,
        ),

        FDProduct(
            bank_name="HDFC",
            annual_rate=Decimal("7.3"),
            minimum_deposit=Decimal("1000"),
            minimum_months=1,
            maximum_months=120,
            compounding=CompoundingFrequency.QUARTERLY,
        ),

        FDProduct(
            bank_name="ICICI",
            annual_rate=Decimal("7.1"),
            minimum_deposit=Decimal("1000"),
            minimum_months=1,
            maximum_months=120,
            compounding=CompoundingFrequency.QUARTERLY,
        ),

    ]

    best = DecisionEngine.find_best_product(
        tenure_months=12,
        products=banks,
    )

    assert best.bank_name == "HDFC"    