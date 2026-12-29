from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/tasks", tags=["tasks"])
_tasks: dict[str, dict] = {}


class Task(BaseModel):
    title: str
    status: str = "pending"


@router.get("")
async def list_tasks():
    return list(_tasks.values())


@router.post("")
async def create_task(task: Task):
    item = {"id": str(__import__("uuid").uuid4()), **task.model_dump()}
    _tasks[item["id"]] = item
    return item


@router.get("/{task_id}")
async def get_task(task_id: str):
    if task_id not in _tasks:
        raise HTTPException(404, "Task not found")
    return _tasks[task_id]


@router.delete("/{task_id}", status_code=204)
async def delete_task(task_id: str):
    if task_id not in _tasks:
        raise HTTPException(404, "Task not found")
    del _tasks[task_id]
