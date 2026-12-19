"""Modelo que representa uma categoria."""

from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from src.infrastructure.database.base import Base

if TYPE_CHECKING:
    from src.infrastructure.database.models.user import UserModel


class CategoryModel(Base):
    """Representa uma categoria no banco de dados.

    Atributos:
        id: Mapped[int]
            O ID da categoria.
        name: Mapped[str]
            O nome da categoria.
        user_id: Mapped[int]
            O ID do usuário que cadastrou a categoria.
    """

    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str]
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))

    user: Mapped["UserModel"] = relationship(back_populates="categories")
