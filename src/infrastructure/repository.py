from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.domain.task import Task
from src.domain.repository import TaskRepository
import uuid

class SQLAlchemyTaskRepository(TaskRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def add(self, task: Task) -> None:
        # Здесь мы сохраняем объект в БД
        self.session.add(task)
        await self.session.commit()

    async def get_by_id(self, task_id: uuid.UUID) -> Task:
        # Здесь мы получаем объект из БД
        result = await self.session.execute(
            select(Task).where(Task.id == task_id)
        )
        return result.scalar_one()