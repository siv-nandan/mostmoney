class FixedIncomeError(Exception):
    """Base exception for fixed income module."""


class ValidationError(FixedIncomeError):
    """Raised when validation fails."""


class StrategyNotFoundError(FixedIncomeError):
    """Raised when no compounding strategy exists."""