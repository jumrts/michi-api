"""Manipuladores de exceções que convertem erros de domínio em respostas HTTP."""

from fastapi import FastAPI
from fastapi import Request
from fastapi.responses import JSONResponse

from src.domain.exceptions import NotFoundError
from src.domain.exceptions import AlreadyExistsError


def register_exception_handlers(app: FastAPI) -> None:
    """Registra todos os manipuladores de exceções de domínio na aplicação FastAPI informada."""

    @app.exception_handler(NotFoundError)
    async def not_found_handler(request: Request, exc: NotFoundError) -> JSONResponse:
        return JSONResponse(status_code=404, content={"detail": str(exc)})

    @app.exception_handler(AlreadyExistsError)
    async def already_exists_handler(
        request: Request, exc: AlreadyExistsError
    ) -> JSONResponse:
        return JSONResponse(status_code=409, content={"detail": str(exc)})
