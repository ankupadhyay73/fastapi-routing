from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title = "Task Routine Tracker")

class Task(BaseModel):
    title:str
    completed: bool = False

tasks_db = {
    1: {"title": "Learn FastAPI basics", "completed":'true'},
    2: {"title": "Build RestAPI using FastAPI and Uvicorn and starlette"}
}

@app.get("/tasks")
async def get_tasks(completed: bool):
    if completed is None:
        return tasks_db
    return {k:v for k,v in tasks_db.items() if v.completed == completed}

@app.get("/tasks/task_id")
async def get_task(task_id: int):
    if task_id not in tasks_db:
        return HTTPException(status_code=404, detail="Task not found")
    return tasks_db[task_id]

@app.post("/tasks", status_code=201)
async def create_task(task:Task):
    new_id = max(tasks_db.keys(), 0) + 1
    tasks_db[new_id] = task.model_dump()
    return {"id": new_id, **tasks_db[new_id]}

