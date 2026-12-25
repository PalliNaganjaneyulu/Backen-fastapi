from fastapi import HTTPException
from sqlalchemy.orm import Session
from src.task.model import TaskModel
from src.task.dtos import TaskSchema 
from datetime import datetime
from src.user.model import UserModel

def create_task(body:TaskSchema, db: Session, userauth: UserModel):
    data = body.model_dump()
    new_task = TaskModel(title= data["title"], description=data["description"], completed=data["completed"], created_at=datetime.utcnow(), updated_at= datetime.utcnow(), user_id=userauth.id)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

def get_tasks(db: Session, userauth: UserModel):
    tasks = db.query(TaskModel).filter(TaskModel.user_id == userauth.id).all()
    return tasks

def get_task_by_id(task_id: int, db: Session):
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task 

def delete_task(task_id: int, db: Session, userauth:UserModel):  
    task:TaskModel = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if task.user_id != userauth.id:
        raise HTTPException(status_code=401, detail="You dont have permission to delete this action")

    db.delete(task)
    db.commit()
    return {"message": "Task deleted successfully"} 

def update_task(body:TaskSchema, task_id:int, db: Session, userauth:UserModel)  :
    one_task:TaskModel =db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404, detail = "Task id is incorrect")

    if one_task.user_id  != userauth.id:
        raise HTTPException(401, detail = "your are not autherized to allow this task")

    
    body = body.model_dump()
    for field, value in body.items():
        setattr(one_task, field, value)
    db.add(one_task)
    db.commit()
    db.refresh(one_task)
    return one_task
