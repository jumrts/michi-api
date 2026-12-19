"""Routes for the Task entity."""

from fastapi import APIRouter

from src.application.use_cases.tasks.create_task import CreateTask
from src.presentation.dependencies.database import DbSession
from src.infrastructure.config.settings import rate_limit_settings
from src.infrastructure.security.rate_limit import limiter
from src.presentation.dependencies.auth import CurrentUser
from src.infrastructure.repositories.sqlalchemy_task_repository import (
    SQLAlchemyTaskRepository,
)
from src.infrastructure.repositories.sqlalchemy_user_repository import (
    SQLAlchemyUserRepository,
)
from src.domain.entities.task import Task

router = APIRouter(prefix="/tasks")


@router.post("/create")
@limiter.limit(rate_limit_settings.default_limit)
async def create_task(
    title: str,
    user: CurrentUser,
    due_date: str,
    db: DbSession,
) -> Task:
    """
    Create a new task.

    Arguments:
        title: str
            The title of the task.
        due_date: str
            The due date of the task.
        user_id: str
            The ID of the user who created the task.

    Returns:
        Task
            The created task.
    """
    return await CreateTask(
        task_repository=SQLAlchemyTaskRepository(db),
        user_repository=SQLAlchemyUserRepository(db),
    ).execute(
        title=title,
        due_date=due_date, 
        user_id=user.id
    )
