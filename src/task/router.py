from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session  
from src.task.controller import create_task, get_tasks
from src.task.dtos import TaskSchema, TaskResponse 
from src.utils.db import get_db
from src.utils.authhelper import is_authenticated
from src.user.model import UserModel


task_router = APIRouter(prefix="/tasks", tags=["Tasks"])

@task_router.get("/health", status_code=status.HTTP_200_OK)
def health_check():
    return {"message": "Task API is healthy."}

@task_router.post("/create", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task_endpoint(body: TaskSchema, db: Session = Depends(get_db),  userauth: UserModel = Depends(is_authenticated)):
    return create_task(body, db)

@task_router.get("/get-tasks", response_model=list[TaskResponse], status_code=status.HTTP_200_OK)
def get_tasks_endpoint(db: Session = Depends(get_db), userauth: UserModel = Depends(is_authenticated)):
    return get_tasks(db)
