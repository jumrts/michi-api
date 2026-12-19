"""Modelo que representa um pagamento."""

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy import func
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from src.infrastructure.database.base import Base

if TYPE_CHECKING:
    from src.infrastructure.database.models.user import UserModel
    from src.infrastructure.database.models.debtor import DebtorModel


class SettlementModel(Base):
    """
    Representa um pagamento no banco de dados.

    Atributos:
        id: Mapped[int]
            O ID do pagamento.
        user_id: Mapped[int]
            O ID do usuário que cadastrou o pagamento.
        debtor_id: Mapped[int]
            O ID do devedor associado ao pagamento.
        period: Mapped[datetime]
            A data de referência do pagamento.
        amount: Mapped[float]
            O valor do pagamento.
        received: Mapped[datetime]
            A data e hora em que o pagamento foi recebido.
    """

    __tablename__ = "settlements"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    debtor_id: Mapped[int] = mapped_column(ForeignKey("debtors.id"))
    period: Mapped[datetime]
    amount: Mapped[float]
    received: Mapped[datetime] = mapped_column(server_default=func.now())

    user: Mapped["UserModel"] = relationship(
        back_populates="settlements",
    )

    debtor: Mapped["DebtorModel"] = relationship(
        back_populates="settlements",
    )
