"""The income's schemas."""

from pydantic import BaseModel
from datetime import date
from decimal import Decimal


class CreateIncomeRequest(BaseModel):
    """The request schema to create a income register.

    Attributes:
        description: str
            The description of the income.
        amount: float
            The amount of the income.
        period: date
            The date of the income.
    """

    description: str
    amount: float
    period: date


class IncomeResponse(BaseModel):
    """The response schema for an income.
    
    Attributes:
        id: 
            The income id.
        description: str
            The description of the income.
        amount: float
            The amount of the income.
        period: date
            The date of the income.
    """

    id: str
    description: str
    amount: Decimal
    period: date