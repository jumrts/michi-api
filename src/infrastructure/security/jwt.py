"""Utilitários para gerenciamento de tokens JWT."""

import jwt

from datetime import UTC
from datetime import datetime
from datetime import timedelta

from src.infrastructure.config.settings import auth_settings


def create_access_token(user_id: int) -> str:
    """Cria um token de acesso JWT."""
    expires_at = datetime.now(UTC) + timedelta(seconds=auth_settings.expiration_seconds)

    payload = {
        "sub": str(user_id),
        "exp": expires_at,
    }

    return jwt.encode(
        payload,
        auth_settings.secret_key,
        algorithm=auth_settings.algorithm,
    )


def decode_access_token(token: str) -> int:
    """Decodifica um token de acesso JWT."""
    try:
        payload = jwt.decode(
            token, auth_settings.secret_key, algorithms=[auth_settings.algorithm]
        )
        return payload.get("sub")
    except jwt.PyJWTError:
        return None
