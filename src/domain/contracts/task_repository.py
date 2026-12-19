
"""Contrato do repositório de tarefas."""

from abc import ABC
from abc import abstractmethod

from src.domain.entities.task import Task


class TaskRepository(ABC):
    """Define o contrato do repositório de tarefas."""

    @abstractmethod
    def create(self, task: Task) -> None:
        """Cria uma nova tarefa no banco de dados."""

    @abstractmethod
    def get(self) -> list[Task]:
        """Retorna todas as tarefas do banco de dados."""

    @abstractmethod
    def get_by_id(self, task_id: int) -> Task:
        """Retorna uma tarefa pelo seu ID no banco de dados."""

    @abstractmethod
    def update(self, task: Task) -> None:
        """Atualiza uma tarefa no banco de dados."""

    @abstractmethod
    def delete(self, task_id: int) -> None:
        """Exclui uma tarefa do banco de dados."""
