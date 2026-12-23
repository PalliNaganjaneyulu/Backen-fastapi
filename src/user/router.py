from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session  
from src.user import controller 
from src.user.dtos import UserResponseSchema, UserSchema, UserPartialUpdateSchema
from src.utils.db import get_db 

user_router = APIRouter(prefix="/users", tags=["Users"])

@user_router.post("/create-user", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
def create_user_endpoint( user: UserSchema, db: Session = Depends(get_db)):
    return controller.create_user(user, db)

@user_router.get("/get-all-users", response_model=list[UserResponseSchema], status_code=status.HTTP_200_OK )
def get_all_users_endpoint(db: Session = Depends(get_db)):
    return controller.get_all_users(db)    

@user_router.delete("/delete-user/{user_id}", status_code=status.HTTP_200_OK)
def delete_user_endpoint(user_id:int, db: Session = Depends(get_db)):
    return controller.delete_user(user_id, db)

@user_router.get("/get-user/{user_id}", response_model=UserResponseSchema, status_code=status.HTTP_200_OK)
def get_user_by_id_endpoint(user_id:int, db: Session = Depends(get_db)):
    return controller.get_user_by_id(user_id, db)

@user_router.put("/update-user/{user_id}", response_model=UserResponseSchema, status_code=status.HTTP_200_OK)
def update_user_endpoint(user_id:int, user: UserSchema, db: Session = Depends(get_db)):
    return controller.update_user(user_id, user, db)   

@user_router.patch("/patch-user/{user_id}", response_model=UserResponseSchema, status_code=status.HTTP_200_OK)
def update_user_endpoint(user_id:int, user: UserPartialUpdateSchema, db: Session = Depends(get_db)):
    return controller.update_user_partial(user_id, user, db)   