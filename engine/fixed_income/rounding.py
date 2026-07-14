from decimal import Decimal, ROUND_HALF_UP

_MONEY_PRECISION = Decimal("0.01")


def money(value: Decimal) -> Decimal:
    return value.quantize(
        _MONEY_PRECISION,
        rounding=ROUND_HALF_UP,
    )