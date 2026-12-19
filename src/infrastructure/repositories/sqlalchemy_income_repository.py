"""SQLAlchemy implementation of the Income repository."""

from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.contracts.income_repository import IncomeRepository
from src.domain.entities.income import Income
from src.infrastructure.database.models.income import IncomeModel

class SQLAlchemyIncomeRepository(IncomeRepository):
    """The SQLAlchemy implementation of the Income repository."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, income: Income, user_id: str) -> Income:
        """
        Create a new income.

        Arguments:
            income: Income
                The income to create.
            user_id: str
                The ID of the user owns the income.

        Returns:
            Income
                The created income.
        """
        model = IncomeModel(
            user_id=user_id,
            description=income.description,
            amount=income.amount,
            periodi=income.period
        )

        self.db.add(model)
        await self.db.commit()
        await self.db.refresh(model)

        return Income(
            id=model.id,
            description=model.description,
            amount=model.amount,
            period=model.period
        )
