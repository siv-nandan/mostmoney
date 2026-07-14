from decimal import Decimal

from engine.breakeven_engine import BreakEvenEngine
from engine.models import ChitDetails

from engine.fixed_income.models import (
    FDProduct,
    CompoundingFrequency,
)


def test_real_scenario_01():

    chit = ChitDetails(
        total_chit_amount=Decimal("500000"),
        total_months=40,
        current_month=5,
        foreman_commission_percent=Decimal("5"),
        minimum_bid=Decimal("375000"),
        maximum_bid=Decimal("475000"),
    )

    products = [
        FDProduct(
            bank_name="SBI",
            annual_rate=Decimal("6.4"),
            minimum_deposit=Decimal("1000"),
            minimum_months=1,
            maximum_months=120,
            compounding=CompoundingFrequency.YEARLY,
        )
    ]

    result = BreakEvenEngine.calculate(
        chit=chit,
        products=products,
    )

    print("\n========== NetMoney Analysis ==========")
    print(f"Bank                : {result.selected_product.bank_name}")
    print(f"Interest Rate       : {result.selected_product.annual_rate}%")
    print(f"Remaining Months    : {result.remaining_months}")
    print(f"Benchmark Wealth    : ₹{result.benchmark_wealth}")
    print(f"Growth Factor       : {result.growth_factor}")
    print(f"Break-even Bid      : ₹{result.break_even_bid}")

    print("\n------ Selected FD ------")
    print(f"Principal           : ₹{result.investment_result.principal}")
    print(f"Interest Earned     : ₹{result.investment_result.interest_earned}")
    print(f"Maturity Amount     : ₹{result.investment_result.maturity_amount}")

    print("=======================================\n")

    # Basic validations
    assert result.break_even_bid > Decimal("0")
    assert result.break_even_bid < chit.total_chit_amount

    assert (
        result.investment_result.maturity_amount
        >= result.benchmark_wealth
    )