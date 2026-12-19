"""Modelo que representa uma receita."""

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from src.infrastructure.database.base import Base

if TYPE_CHECKING:
    from src.infrastructure.database.models.user import UserModel


class IncomeModel(Base):
    """Representa uma receita no banco de dados.

    Atributos:
        id: Mapped[int]
            O ID da receita.
        user_id: Mapped[int]
            O ID do usuário que cadastrou a receita.
        description: Mapped[str]
            A descrição da receita.
        amount: Mapped[float]
            O valor da receita.
        period: Mapped[datetime]
            A data de referência da receita.
    """

    __tablename__ = "incomes"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    description: Mapped[str]
    amount: Mapped[float]
    period: Mapped[datetime]

    user: Mapped["UserModel"] = relationship(
        back_populates="incomes",
    )
