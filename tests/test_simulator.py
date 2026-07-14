from decimal import Decimal

from engine.simulator import Simulator

from engine.models import (
    ChitDetails,
    SimulationInput,
)

from engine.fixed_income.models import (
    FDProduct,
    CompoundingFrequency,
)


def test_simulator():

    chit = ChitDetails(
    total_chit_amount=Decimal("1000000"),
    total_months=20,
    current_month=10,
    foreman_commission_percent=Decimal("5"),
    minimum_bid=Decimal("700000"),
    maximum_bid=Decimal("1000000"),
)

    simulation = SimulationInput(
        chit=chit,
        bid_amount=Decimal("840000"),
    )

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

    ]

    result = Simulator.simulate(
        simulation,
        banks,
    )

    assert result.amount_received == Decimal("840000")

    assert result.remaining_months == 10

    assert result.investment_result.bank_name == "HDFC"