from dataclasses import dataclass
from datetime import datetime
import uuid

@dataclass
class Task:
    id: uuid.UUID
    title: str
    status: str
    created_at: datetime

    def complete(self):
        if self.status == "completed":
            raise ValueError("Task already completed")
        self.status = "completed"