"""Esquemas de dados relacionados às receitas."""

from datetime import date
from decimal import Decimal

from pydantic import BaseModel


class CreateIncomeRequest(BaseModel):
    """Esquema de requisição para cadastrar uma nova receita.

    Atributos:
        description: str
            A descrição da receita.
        amount: float
            O valor da receita.
        period: date
            A data de referência da receita.
    """

    description: str
    amount: float
    period: date


class IncomeResponse(BaseModel):
    """Esquema de resposta de uma receita.

    Atributos:
        id: str
            O ID da receita.
        description: str
            A descrição da receita.
        amount: Decimal
            O valor da receita.
        period: date
            A data de referência da receita.
    """

    id: str
    description: str
    amount: Decimal
    period: date
