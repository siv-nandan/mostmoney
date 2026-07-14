from .exceptions import ValidationError
from .models import FDInvestment, FDProduct


class FDValidator:

    @staticmethod
    def validate(
        investment: FDInvestment,
        product: FDProduct,
    ) -> None:

        if investment.principal <= 0:
            raise ValidationError(
                "Principal must be greater than zero."
            )

        if investment.principal < product.minimum_deposit:
            raise ValidationError(
                f"Minimum deposit is {product.minimum_deposit}"
            )

        if (
            investment.tenure_months
            < product.minimum_months
        ):
            raise ValidationError(
                f"Minimum tenure is {product.minimum_months} months."
            )

        if (
            investment.tenure_months
            > product.maximum_months
        ):
            raise ValidationError(
                f"Maximum tenure is {product.maximum_months} months."
            )

        if product.annual_rate <= 0:
            raise ValidationError(
                "Interest rate must be positive."
            )