"""The Task entity."""

from dataclasses import dataclass


@dataclass
class Task:
    """
    A task represents a unit of work that needs to be completed.

    Attributes:
        title: str
            The title of the task.
        due_date: datetime
            The due date of the task.
        completed: bool
            Whether the task is completed or not.
        id: int | None
            The task ID. None until it is saved.
    """

    title: str
    due_date: str
    completed: bool
    id: int | None = None


    def complete(self) -> None:
        """Mark the task as completed."""
        if self.completed:
            raise ValueError("Task is already completed")
        self.completed = True
