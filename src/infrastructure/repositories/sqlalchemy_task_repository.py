"""Implementação do repositório de tarefas utilizando SQLAlchemy."""

from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.contracts.task_repository import TaskRepository
from src.domain.entities.task import Task
from src.infrastructure.database.models.task import TaskModel


class SQLAlchemyTaskRepository(TaskRepository):
    """Implementação do repositório de tarefas utilizando SQLAlchemy."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, task: Task, user_id: str) -> Task:
        """
        Cria uma nova tarefa.

        Argumentos:
            task: Task
                A tarefa a ser criada.
            user_id: str
                O ID do usuário que criou a tarefa.

        Retorna:
            Task
                A tarefa criada.
        """
        model = TaskModel(
            user_id=user_id,
            title=task.title,
            completed=task.completed,
            due_date=task.due_date,
        )

        self.db.add(model)
        await self.db.commit()
        await self.db.refresh(model)

        return Task(
            title=model.title, completed=model.completed, due_date=model.due_date
        )
