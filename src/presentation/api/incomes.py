"""Routes for the Incomes actions."""

from fastapi import APIRouter, Request

from src.infrastructure.config.settings import rate_limit_settings
from src.infrastructure.security.rate_limit import limiter
from src.presentation.dependencies.auth import CurrentUser
from src.presentation.dependencies.database import DbSession
from src.presentation.dependencies.database import DbSession
from src.presentation.schemas.income import CreateIncomeRequest
from src.presentation.schemas.income import IncomeResponse
from src.application.use_cases.incomes.income import Income
from src.infrastructure.repositories.sqlalchemy_user_repository import SQLAlchemyUserRepository
from src.infrastructure.repositories.sqlalchemy_income_repository import SQLAlchemyIncomeRepository

router = APIRouter(prefix="/incomes")

@router.post("/create")
@limiter.limit(rate_limit_settings.default_limit)
async def create(
    request: Request,
    data: CreateIncomeRequest,
    user: CurrentUser,
    db: DbSession,
) -> IncomeResponse:
    """
    Create a new task.

    Arguments:
        title: str
            The title of the task.
        due_date: str
            The due date of the task.
        user_id: str
            The ID of the user who created the task.

    Returns:
        Task
            The created task.
    """
    return await Income(
        user_repository=SQLAlchemyUserRepository(db),
        income_repository=SQLAlchemyIncomeRepository(db)
    ).create(
        user_id=user.id,
        description=data.description,
        amount=data.amount,
        period=data.period
    )