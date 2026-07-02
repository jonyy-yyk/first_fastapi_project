from fastapi import FastAPI
from src.application.task_service import TaskService
from src.infrastructure.repository import SQLAlchemyTaskRepository
from src.infrastructure.database import async_session

app = FastAPI()

# Это простейший пример того, как сервис связывается с репозиторием
# В реальности мы будем использовать Dependency Injection (Depends)
@app.post("/tasks/{task_id}/complete")
async def complete_task(task_id: str):
    async with async_session() as session:
        repo = SQLAlchemyTaskRepository(session)
        # Здесь мы пока упрощенно вызываем сервис
        # (в следующем шаге мы добавим инициализацию брокера)
        return {"message": f"Task {task_id} processed"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)