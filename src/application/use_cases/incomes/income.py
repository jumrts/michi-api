"""Caso de uso de criação de receita."""

from src.domain.contracts.user_repository import UserRepository
from src.domain.contracts.income_repository import IncomeRepository
from src.domain.entities.income import Income
from decimal import Decimal
from datetime import date
from src.domain.exceptions import NotFoundError


class Income:
    """Cria uma nova receita."""

    def __init__(
        self,
        user_repository: UserRepository,
        income_repository: IncomeRepository
    ) -> None:
        self.user_repository = user_repository
        self.income_repository = income_repository

    async def create(
        self,
        user_id: int,
        description: str,
        amount: Decimal,
        period: date
    ) -> Income:
        """
        Cria uma nova receita.

        Argumentos:
            user_id: int
                O ID do proprietário da receita.
            description: str
                A descrição da receita.
            amount: Decimal
                O valor da receita.
            period: date
                A data de recebimento da receita.

        Retorna:
            Income
                A receita criada.
        """
        user = await self.user_repository.get_by_id(user_id)

        if user is None:
            raise NotFoundError("Usuário não encotrado.")

        income = Income(
            user_id=user_id,
            description=description,
            amount=amount,
            period=period
        )

        return await self.income_repository.save(income)
