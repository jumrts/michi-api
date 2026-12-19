"""Caso de uso de login."""

from src.domain.entities.user import User
from src.domain.exceptions import InvalidCredentialsError
from src.infrastructure.security.jwt import create_access_token
from src.infrastructure.security.password import verify_password


class Login:
    """
    Autentica um usuário.

    Busca o usuário pelo e-mail, confere a senha informada com o hash
    armazenado e, se estiver correta, gera o token de acesso.
    """

    def __init__(self, user_repository):
        """Inicializa o caso de uso com o repositório de usuários."""
        self._user_repository = user_repository

    async def execute(self, email: str, password: str) -> tuple[User, str]:
        """
        Autentica um usuário.

        Retorna o mesmo erro tanto para e-mail inexistente quanto para senha
        incorreta, para não revelar quais e-mails estão cadastrados.

        Argumentos:
            email: str
                O e-mail do usuário.
            password: str
                A senha do usuário.

        Retorna:
            tuple[User, str]
                O usuário e o token de acesso.

        Levanta:
            InvalidCredentialsError
                Se o e-mail não existir ou a senha estiver incorreta.
        """

        user = await self._user_repository.get_by_email(email)

        if not user:
            raise InvalidCredentialsError("Credenciais inválidas.")

        if not verify_password(password, user.password):
            raise InvalidCredentialsError("Credenciais inválidas.")

        token = create_access_token(user.id)

        return User(
            id=user.id,
            name=user.name,
            email=user.email,
        ), token
