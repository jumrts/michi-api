"""Rotas de autenticação da API."""

from fastapi import APIRouter
from fastapi import Request
from fastapi import Response

from src.application.use_cases.auth.login import Login
from src.application.use_cases.auth.register import Register
from src.infrastructure.config.settings import auth_settings
from src.infrastructure.config.settings import rate_limit_settings
from src.infrastructure.repositories.sqlalchemy_user_repository import SQLAlchemyUserRepository
from src.presentation.dependencies.auth import CurrentUser
from src.presentation.dependencies.database import DbSession
from src.infrastructure.security.rate_limit import limiter
from src.presentation.schemas.auth import LoginRequest
from src.presentation.schemas.user import CreateUserRequest
from src.presentation.schemas.user import UserResponse


router = APIRouter(prefix="/auth")


@router.post("/register")
@limiter.limit(rate_limit_settings.auth_limit)
async def register(
    request: Request,
    response: Response,
    data: CreateUserRequest,
    db: DbSession,
) -> UserResponse:
    """
    Registra um novo usuário.

    Argumentos:
        data: CreateUserRequest
            Os dados do usuário, incluindo nome, e-mail e senha.
        db: DbSession
            A sessão do banco de dados.

    Retorna:
        UserResponse
            Os dados do usuário cadastrado.
    """
    user = await Register(user_repository=SQLAlchemyUserRepository(db)).execute(
        name=data.name, email=data.email, password=data.password
    )

    return UserResponse(
        id=str(user.id),
        name=user.name,
        email=user.email,
    )


@router.post("/login")
@limiter.limit(rate_limit_settings.auth_limit)
async def login(
    request: Request,
    response: Response,
    data: LoginRequest,
    db: DbSession,
) -> UserResponse:
    """
    Autentica um usuário e configura um cookie com o token de acesso.

    O cookie contém o token JWT utilizado para autenticar as próximas
    requisições do usuário.

    Argumentos:
        data: LoginRequest
            As credenciais de acesso do usuário.
        db: DbSession
            A sessão do banco de dados.

    Retorna:
        UserResponse
            Os dados do usuário autenticado.
    """
    user, token = await Login(user_repository=SQLAlchemyUserRepository(db)).execute(
        email=data.email, password=data.password
    )

    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        secure=auth_settings.cookie_secure,
        samesite="lax",
        max_age=auth_settings.expiration_seconds,
        path="/",
    )

    return UserResponse(
        id=str(user.id),
        name=user.name,
        email=user.email,
    )


@router.get("/me")
@limiter.limit(rate_limit_settings.default_limit)
async def get_me(request: Request, user: CurrentUser) -> UserResponse:
    """
    Recupera os dados do usuário autenticado.

    Obtém o cookie da requisição, decodifica o token JWT para identificar
    o usuário e utiliza seu ID para recuperar seus dados.

    Argumentos:
        request: Request
            O objeto que representa a requisição HTTP.
        user: CurrentUser
            O usuário autenticado.

    Retorna:
        UserResponse
            Os dados do usuário autenticado.
    """
    return UserResponse(id=str(user.id), name=user.name, email=user.email)
