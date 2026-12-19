"""Create income use case."""

from src.domain.contracts.user_repository import UserRepository
from src.domain.contracts.income_repository import IncomeRepository
from src.domain.entities.income import Income
from decimal import Decimal
from datetime import date
from src.domain.exceptions import NotFoundError


class Income:
    """Create a new income."""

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
        Create a new income.

        Arguments:
            user_id: int
                The ID of the income's owner.
            description: str
                The income description.
            amount: Decimal
                The value of income.
            period: date
                The received income date.

        Returns:
            Income
                The created income.
        """
        user = await self.user_repository.get_by_id(user_id)

        if user is None:
            raise NotFoundError("User not found")

        income = Income(
            user_id=user_id,
            description=description,
            amount=amount,
            period=period
        )

        return await self.income_repository.save(income)