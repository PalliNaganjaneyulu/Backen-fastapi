from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session  
from src.task import controller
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
    print({"userauth": userauth.id})
    return controller.create_task(body, db, userauth)

@task_router.get("/get-tasks", response_model=list[TaskResponse], status_code=status.HTTP_200_OK)
def get_tasks_endpoint(db: Session = Depends(get_db), userauth: UserModel = Depends(is_authenticated)):
    return controller.get_tasks(db, userauth)

@task_router.get("/get-task/{task_id}", response_model=TaskResponse, status_code=status.HTTP_200_OK)
def get_task_by_id_endpoint(task_id: int, db: Session = Depends(get_db), userauth: UserModel = Depends(is_authenticated)):
    return controller.get_task_by_id(task_id, db)

@task_router.delete("/delete-task/{task_id}", status_code=status.HTTP_200_OK)
def delete_task_endpoint(task_id: int, db: Session = Depends(get_db), userauth  : UserModel = Depends(is_authenticated)):
    return controller.delete_task(task_id, db, userauth)

@task_router.put("/update-task/{task_id}", response_model=TaskResponse, status_code=status.HTTP_200_OK)
def update_task_endpoint(body: TaskSchema, task_id: int, db: Session = Depends(get_db), userauth: UserModel = Depends(is_authenticated)):
    return controller.update_task(body, task_id, db, userauth)  
