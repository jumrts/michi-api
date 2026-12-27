"""Rotas para as operações relacionadas a cobranças."""

from fastapi import APIRouter

router = APIRouter(prefix="/bills")

# @router.post("/create")
# @limiter.limit(rate_limit_settings.default_limit)
# async def create(
#     request: Request,
#     data: CreateBillRequest,
#     user: CurrentUser,
#     db: Annotated[AsyncSession, Depends(get_db)],
# )
