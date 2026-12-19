"""Rotas para as operações relacionadas a cobranças."""

from fastapi import APIRouter

from src.infrastructure.config.settings import rate_limit_settings
from src.infrastructure.security.rate_limit import limiter



router = APIRouter(prefix="/bills")

# @router.post("/create")
# @limiter.limit(rate_limit_settings.default_limit)
# async def create(
#     request: Request,
#     data: CreateBillRequest,
#     user: CurrentUser,
#     db: Annotated[AsyncSession, Depends(get_db)],
# )