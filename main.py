from fastapi import FastAPI, HTTPException
from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()
tasks = []  
class Task(BaseModel):
    title: str
    priority: str

@app.get("/")
def home():
    return {"message": "Welcome to DayMate!"}

@app.post("/tasks")
def create_task(task: Task):
    new_task = {
        "id": len(tasks) + 1,
        "title": task.title,
        "priority": task.priority
    }

    tasks.append(new_task)

    return {
        "message": "Task created successfully",
        "task": new_task
    }
@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):

    for task in tasks:
        if task["id"] == task_id:
            task["title"] = updated_task.title
            task["priority"] = updated_task.priority

            return {
                "message": "Task updated successfully",
                "task": task
            }

    raise HTTPException(status_code=404, detail="Task not found")
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)

            return {
                "message": "Task deleted successfully",
                "task": task
            }

    raise HTTPException(status_code=404, detail="Task not found")