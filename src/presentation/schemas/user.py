"""Esquemas de dados relacionados aos usuários."""

from pydantic import BaseModel
from pydantic import EmailStr

class CreateUserRequest(BaseModel):
    """Esquema de requisição para cadastrar um novo usuário.

    Atributos:
        name: str
            O nome do usuário.
        email: EmailStr
            O endereço de e-mail do usuário.
        password: str
            A senha do usuário.
    """

    name: str
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    """Esquema de resposta com os dados de um usuário.

    Atributos:
        id: str
            O ID do usuário.
        name: str
            O nome do usuário.
        email: str
            O endereço de e-mail do usuário.
    """

    id: str
    name: str
    email: str
