"""Caso de uso de criação de tarefa."""

from datetime import date

from src.domain.contracts.task_repository import TaskRepository
from src.domain.contracts.user_repository import UserRepository
from src.domain.entities.task import Task
from src.domain.exceptions import NotFoundError


class CreateTask:
    """Cria uma nova tarefa."""

    def __init__(
        self,
        task_repository: TaskRepository,
        user_repository: UserRepository,
    ) -> None: 
        self.task_repository = task_repository
        self.user_repository = user_repository

    async def execute(
        self,
        title: str,
        due_date: date,
        user_id: int,
    ) -> Task:
        """
        Cria uma nova tarefa.

        Argumentos:
            title: str
                O título da tarefa.
            due_date: date
                A data de vencimento da tarefa.
            user_id: int
                O ID do usuário que criou a tarefa.

        Retorna:
            Task
                A tarefa criada.
        """
        user = await self.user_repository.get_by_id(user_id)

        if user is None:
            raise NotFoundError("Usuário não encontrado.")

        task = Task(
            title=title,
            due_date=due_date,
            completed=False,
            user_id=user_id,
        )

        return await self.task_repository.save(task)
