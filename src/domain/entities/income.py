"""The Income entity."""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass
class Income:
    """An income represents a financial transaction that increases the user's wealth.

    Attributes:
        user_id: int
            The ID of the user who created the income.
        description: str
            The description of the income.
        amount: Decimal
            The amount of the income.
        period: date
            The period for which the income is valid.
        id: int | None
            The income ID. None until it is saved.
    """

    user_id: int
    description: str
    amount: Decimal
    period: date
    id: int | None = None