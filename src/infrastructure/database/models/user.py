"""Modelo que representa um usuário."""

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import func
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from src.infrastructure.database.base import Base
from src.infrastructure.database.models.category import CategoryModel
from src.infrastructure.database.models.income import IncomeModel
from src.infrastructure.database.models.settlement import SettlementModel

if TYPE_CHECKING:
    from src.infrastructure.database.models.task import TaskModel
    from src.infrastructure.database.models.debtor import DebtorModel


class UserModel(Base):
    """
    Representa um usuário no banco de dados.

    Atributos:
        id: Mapped[int]
            O ID do usuário.
        name: Mapped[str]
            O nome do usuário.
        email: Mapped[str]
            O endereço de e-mail do usuário.
        password: Mapped[str]
            A senha do usuário.
        created_at: Mapped[datetime]
            A data e hora em que o usuário foi criado.
        updated_at: Mapped[datetime]
            A data e hora da última atualização do usuário.
        tasks: Mapped[list[TaskModel]]
            A lista de tarefas cadastradas pelo usuário.
        debtors: Mapped[list[DebtorModel]]
            A lista de devedores associados ao usuário.
        incomes: Mapped[list[IncomeModel]]
            A lista de receitas cadastradas pelo usuário.
        categories: Mapped[list[CategoryModel]]
            A lista de categorias cadastradas pelo usuário.
        settlements: Mapped[list[SettlementModel]]
            A lista de acertos associados ao usuário.
    """

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str]
    email: Mapped[str]
    password: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        server_default=func.now(), onupdate=func.now()
    )

    tasks: Mapped[list["TaskModel"]] = relationship(
        back_populates="user",
    )

    debtors: Mapped[list["DebtorModel"]] = relationship(
        back_populates="user",
    )

    incomes: Mapped[list["IncomeModel"]] = relationship(
        back_populates="user",
    )

    categories: Mapped[list["CategoryModel"]] = relationship(
        back_populates="user",
    )

    settlements: Mapped[list["SettlementModel"]] = relationship(
        back_populates="user",
    )