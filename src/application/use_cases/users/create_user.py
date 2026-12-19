
"""Caso de uso de criação de usuário."""

from src.domain.contracts.user_repository import UserRepository
from src.domain.entities.user import User
from src.domain.exceptions import AlreadyExistsError
from src.infrastructure.security.password import hash_password


class CreateUser:
    """Cria um novo usuário."""

    def __init__(self, user_repository: UserRepository):
        """Inicializa o caso de uso com o repositório de usuários."""
        self._user_repository = user_repository

    async def execute(self, name: str, email: str, password: str) -> User:
        """
        Cria um novo usuário.

        Verifica se o usuário já está cadastrado.

        Argumentos:
            name: str
                O nome do usuário.
            email: str
                O e-mail do usuário.
            password: str
                A senha do usuário.

        Retorna:
            User
                O usuário criado.

        Levanta:
            AlreadyExistsError
                Se já existir um usuário cadastrado com o e-mail informado.
        """
        already_exists = await self._user_repository.get_by_email(email)

        if already_exists:
            raise AlreadyExistsError("Não foi possível realizar o cadastro.")

        user = User(name=name, email=email, password=hash_password(password))

        return await self._user_repository.create(user)
