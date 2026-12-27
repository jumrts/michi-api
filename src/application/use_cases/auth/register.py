"""Caso de uso de registro."""

from src.application.use_cases.users.create_user import CreateUser
from src.domain.contracts.user_repository import UserRepository
from src.domain.entities.user import User


class Register:
    def __init__(self, user_repository: UserRepository):
        """Inicializa o caso de uso com o repositório de usuários."""
        self._user_repository = user_repository

    async def execute(
        self,
        name: str,
        email: str,
        password: str,
    ) -> User:
        """
        Registra um novo usuário.

        Argumentos:
            name: str
                O nome do usuário.
            email: str
                O e-mail do usuário.
            password: str
                A senha do usuário.

        Retorna:
            User
                O usuário que foi criado.
        """
        user = await CreateUser(user_repository=self._user_repository).execute(
            name=name,
            email=email,
            password=password,
        )

        return User(
            id=str(user.id),
            name=user.name,
            email=user.email,
        )
