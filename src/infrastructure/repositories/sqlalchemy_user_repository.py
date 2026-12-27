"""Implementação do repositório de usuários utilizando SQLAlchemy."""

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.contracts.user_repository import UserRepository
from src.domain.entities.user import User
from src.domain.exceptions import NotFoundError
from src.infrastructure.database.models.user import UserModel


class SQLAlchemyUserRepository(UserRepository):
    """Implementação do repositório de usuários utilizando SQLAlchemy."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, user: User) -> User:
        """
        Cria um novo usuário.

        Argumentos:
            user: User
                O usuário a ser criado.

        Retorna:
            User
                O usuário criado.
        """
        model = UserModel(
            name=user.name,
            email=user.email,
            password=user.password,
        )

        self.db.add(model)
        await self.db.commit()
        await self.db.refresh(model)

        return User(
            id=model.id,
            email=model.email,
            name=model.name,
        )

    async def get(self) -> list[User]:
        """
        Recupera todos os usuários.

        Retorna:
            list[User]
                Uma lista de usuários.
        """
        return await self.db.execute(UserModel.query.all())

    async def get_by_id(self, user_id: int) -> User:
        """
        Recupera um usuário pelo seu ID.

        Argumentos:
            user_id: int
                O ID do usuário a ser recuperado.

        Retorna:
            User
                O usuário correspondente ao ID informado.
        """
        return await self.db.execute(UserModel.query.get(user_id))

    async def get_by_email(self, email: str) -> User:
        """
        Recupera um usuário pelo seu endereço de e-mail.

        Argumentos:
            email: str
                O endereço de e-mail do usuário a ser recuperado.

        Retorna:
            User
                O usuário correspondente ao e-mail informado.
        """
        stmt = select(UserModel).where(UserModel.email == email)
        result = await self.db.execute(stmt)

        return result.scalar_one_or_none()

    async def update(self, user: User) -> None:
        """
        Atualiza os dados de um usuário.

        Argumentos:
            user: User
                O usuário com os dados atualizados.
        """
        stmt = select(UserModel).where(UserModel.id == user.id)
        result = await self.db.execute(stmt)

        user_model = result.scalar_one_or_none()

        if user_model is None:
            raise NotFoundError("User not found")

        user_model.name = user.name
        user_model.email = user.email
        user_model.password = user.password

        await self.db.commit()
        await self.db.refresh(user_model)

    async def delete(self, user_id: int) -> None:
        """
        Exclui um usuário.

        Argumentos:
            user_id: int
                O ID do usuário a ser excluído.
        """
        stmt = delete(UserModel).where(UserModel.id == user_id)

        await self.db.execute(stmt)
        await self.db.commit()
