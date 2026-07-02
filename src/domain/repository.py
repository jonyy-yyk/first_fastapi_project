from abc import ABC, abstractmethod
from src.domain.task import Task
import uuid

class TaskRepository(ABC):
    @abstractmethod
    def add(self, task: Task) -> None:
        """Сохранить новую задачу."""
        pass

    @abstractmethod
    def get_by_id(self, task_id: uuid.UUID) -> Task:
        """Получить задачу по её ID."""
        pass