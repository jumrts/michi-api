"""Entidade que representa uma receita."""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass
class Income:
    """Representa uma transação financeira que aumenta o patrimônio do usuário.

    Atributos:
        user_id: int
            O ID do usuário que cadastrou a receita.
        description: str
            A descrição da receita.
        amount: Decimal
            O valor da receita.
        period: date
            O período ao qual a receita se refere.
        id: int | None
            O ID da receita. Permanece None até que seja salva no banco de dados.
    """

    user_id: int
    description: str
    amount: Decimal
    period: date
    id: int | None = None
