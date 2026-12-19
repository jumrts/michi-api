"""Modelo que representa uma tarefa."""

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


class TaskModel(Base):
    """
    Representa uma tarefa no banco de dados.

    Atributos:
        id: Mapped[int]
            O ID da tarefa.
        user_id: Mapped[int]
            O ID do usuário que cadastrou a tarefa.
        title: Mapped[str]
            O título da tarefa.
        completed: Mapped[bool]
            Indica se a tarefa foi concluída.
        due_date: Mapped[datetime | None]
            A data e hora limite para conclusão da tarefa.
        created_at: Mapped[datetime]
            A data e hora em que a tarefa foi criada.
        updated_at: Mapped[datetime]
            A data e hora da última atualização da tarefa.
    """

    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    title: Mapped[str]
    completed: Mapped[bool] = mapped_column(default=False)
    due_date: Mapped[datetime | None]
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        server_default=func.now(), onupdate=func.now()
    )

    user: Mapped["UserModel"] = relationship(
        back_populates="tasks",
    )
