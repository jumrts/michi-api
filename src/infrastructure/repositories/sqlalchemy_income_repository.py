"""Implementação do repositório de receitas utilizando SQLAlchemy."""

from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.contracts.income_repository import IncomeRepository
from src.domain.entities.income import Income
from src.infrastructure.database.models.income import IncomeModel


class SQLAlchemyIncomeRepository(IncomeRepository):
    """Implementação do repositório de receitas utilizando SQLAlchemy."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, income: Income, user_id: str) -> Income:
        """
        Cria uma nova receita.

        Argumentos:
            income: Income
                A receita a ser criada.
            user_id: str
                O ID do usuário proprietário da receita.

        Retorna:
            Income
                A receita criada.
        """
        model = IncomeModel(
            user_id=user_id,
            description=income.description,
            amount=income.amount,
            periodi=income.period,
        )

        self.db.add(model)
        await self.db.commit()
        await self.db.refresh(model)

        return Income(
            id=model.id,
            description=model.description,
            amount=model.amount,
            period=model.period,
        )
