"""Routes for the Auth."""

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
    Register a new user.

    Arguments:
        name: str
            The name of the user.
        email: str
            The email of the user.
        password: str
            The password of the user.

    Returns:
        UserResponse
            The user.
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
    Login a user.

    Set a cookie with the access token to
    be used in the future requests.

    Arguments:
        email: str
            The email of the user.
        password: str
            The password of the user.

    Returns:
        UserResponse
            The user.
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
    Get the current user.

    Get the cookie from the request and decode it to get the user ID.
    Then get the user from the database using the user ID.

    Arguments:
        request: Request
            The request object.
        user: CurrentUser
            The user authenticated.

    Returns:
        UserResponse
            The user.
    """
    return UserResponse(id=str(user.id), name=user.name, email=user.email)