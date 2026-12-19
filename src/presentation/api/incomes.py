"""Rotas para as operações relacionadas a receitas."""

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
    Cadastra uma nova receita.

    Argumentos:
        request: Request
            O objeto que representa a requisição HTTP.
        data: CreateIncomeRequest
            Os dados da receita, incluindo descrição, valor e período.
        user: CurrentUser
            O usuário autenticado responsável pelo cadastro.
        db: DbSession
            A sessão do banco de dados.

    Retorna:
        IncomeResponse
            Os dados da receita cadastrada.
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
