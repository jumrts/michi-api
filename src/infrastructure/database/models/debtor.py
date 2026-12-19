"""Modelo que representa um devedor."""

from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from src.infrastructure.database.base import Base
from src.infrastructure.database.models.settlement import SettlementModel

if TYPE_CHECKING:
    from src.infrastructure.database.models.user import UserModel


class DebtorModel(Base):
    """Representa um devedor no banco de dados.

    Atributos:
        id: Mapped[int]
            O ID do devedor.
        name: Mapped[str]
            O nome do devedor.
        user_id: Mapped[int]
            O ID do usuário que cadastrou o devedor.
        is_me: Mapped[bool]
            Indica se o próprio usuário é o devedor.
    """

    __tablename__ = "debtors"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str]
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    is_me: Mapped[bool] = mapped_column(default=False)

    user: Mapped["UserModel"] = relationship(
        back_populates="debtors",
    )

    settlements: Mapped[list["SettlementModel"]] = relationship(
        back_populates="debtor",
    )
