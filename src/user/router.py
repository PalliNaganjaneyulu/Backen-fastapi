from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session  
from src.user.controller import create_user, get_all_users
from src.user.dtos import UserResponseSchema, UserSchema
from src.utils.db import get_db 




user_router = APIRouter(prefix="/users", tags=["Users"])

@user_router.post("/create-user", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
def create_user_endpoint( user: UserSchema, db: Session = Depends(get_db)):
    return create_user(user, db)

@user_router.get("/get-all-users", response_model=list[UserResponseSchema], status_code=status.HTTP_200_OK )
def get_all_users_endpoint(db: Session = Depends(get_db)):
    return get_all_users(db)  
