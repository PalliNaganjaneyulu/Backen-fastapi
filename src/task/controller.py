from fastapi import HTTPException
from sqlalchemy.orm import Session
from src.task.model import TaskModel
from src.task.dtos import TaskSchema 
from datetime import datetime


def create_task(body:TaskSchema, db: Session):
    data = body.model_dump()
    new_task = TaskModel(title= data["title"], description=data["description"], completed=data["completed"], created_at=datetime.utcnow(), updated_at= datetime.utcnow())
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

def get_tasks(db: Session):
    tasks = db.query(TaskModel).all()
    return tasks
