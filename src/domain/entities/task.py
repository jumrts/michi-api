"""Entidade que representa uma tarefa."""

from dataclasses import dataclass


@dataclass
class Task:
    """
    Representa uma atividade que precisa ser realizada.

    Atributos:
        title: str
            O título da tarefa.
        due_date: str
            A data de vencimento da tarefa.
        completed: bool
            Indica se a tarefa foi concluída.
        id: int | None
            O ID da tarefa. Permanece None até que seja salva no banco de dados.
    """

    title: str
    due_date: str
    completed: bool
    id: int | None = None

    def complete(self) -> None:
        """Marca a tarefa como concluída."""
        if self.completed:
            raise ValueError("Task is already completed")
        self.completed = True
