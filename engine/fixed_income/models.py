from dataclasses import dataclass
from decimal import Decimal
from enum import Enum


class CompoundingFrequency(Enum):
    SIMPLE = 0
    MONTHLY = 12
    QUARTERLY = 4
    HALF_YEARLY = 2
    YEARLY = 1


@dataclass(frozen=True)
class FDProduct:
    bank_name: str
    annual_rate: Decimal
    minimum_deposit: Decimal
    minimum_months: int
    maximum_months: int
    compounding: CompoundingFrequency


@dataclass(frozen=True)
class FDInvestment:
    principal: Decimal
    tenure_months: int


@dataclass(frozen=True)
class FDResult:
    principal: Decimal
    interest_earned: Decimal
    maturity_amount: Decimal
    annual_rate: Decimal
    tenure_months: int
    bank_name: str