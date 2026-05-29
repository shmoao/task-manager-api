from fastapi import FastAPI, HTTPException
from database import init_db, get_all_tasks, get_task_by_id, create_task, update_task, delete_task
from models import TaskCreate, TaskUpdate

app = FastAPI(
    title="Task Manager API",
    description="A simple REST API for managing tasks.",
    version="1.0.0"
)

@app.on_event("startup")
def startup():
    init_db()

@app.get("/tasks", summary="Get all tasks")
def list_tasks(status: str = None):
    """Return all tasks. Optionally filter by status: todo, in_progress, done."""
    tasks = get_all_tasks()
    if status:
        tasks = [t for t in tasks if t["status"] == status]
    return tasks

@app.get("/tasks/{task_id}", summary="Get a task by ID")
def get_task(task_id: int):
    task = get_task_by_id(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.post("/tasks", status_code=201, summary="Create a new task")
def add_task(task: TaskCreate):
    return create_task(task.title, task.description, task.status)

@app.put("/tasks/{task_id}", summary="Update a task")
def edit_task(task_id: int, task: TaskUpdate):
    updated = update_task(task_id, task.title, task.description, task.status)
    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated

@app.delete("/tasks/{task_id}", status_code=204, summary="Delete a task")
def remove_task(task_id: int):
    deleted = delete_task(task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
