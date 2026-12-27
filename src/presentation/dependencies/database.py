"""Dependências relacionadas ao banco de dados."""

from collections.abc import AsyncGenerator
from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.infrastructure.database.session import async_session_factory


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Disponibiliza uma sessão do banco de dados durante a execução de uma requisição."""
    async with async_session_factory() as session:
        yield session


DbSession = Annotated[AsyncSession, Depends(get_db)]
