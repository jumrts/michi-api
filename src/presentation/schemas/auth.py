"""Esquemas de dados relacionados à autenticação."""

from pydantic import BaseModel


class LoginRequest(BaseModel):
    """
    Esquema de requisição para autenticação de um usuário.

    Atributos:
        email: str
            O endereço de e-mail do usuário.
        password: str
            A senha do usuário.
    """

    email: str
    password: str
