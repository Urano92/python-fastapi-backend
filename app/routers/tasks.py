from fastapi import APIRouter, Depends
from app.schemas.tasks import TaskCreate, TaskResponse

router = APIRouter()

@router.post('/', response_model=TaskResponse)
def create_task(task: TaskCreate):
    # Aquí iría la lógica del service
    return {**task.dict(), 'id': 1, 'completed': False}