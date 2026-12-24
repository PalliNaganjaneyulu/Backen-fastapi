from fastapi import APIRouter, HTTPException, status, Depends, Request
from sqlalchemy.orm import Session  
from src.user import controller 
from src.user.dtos import UserResponseSchema, UserSchema, UserPartialUpdateSchema, LoginSchema
from src.utils.db import get_db 
from src.utils.authhelper import is_authenticated

user_router = APIRouter(prefix="/users", tags=["Users"])

@user_router.post("/create-user", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
# @user_router.post("/create-user", status_code=status.HTTP_201_CREATED)
def create_user_endpoint( user: UserSchema, db: Session = Depends(get_db), userauth: UserModel = Depends(is_authenticated)):
    return controller.create_user(user, db)

@user_router.get("/get-all-users", response_model=list[UserResponseSchema], status_code=status.HTTP_200_OK )
def get_all_users_endpoint(db: Session = Depends(get_db), userauth: UserModel = Depends(is_authenticated)):
    return controller.get_all_users(db)    

@user_router.delete("/delete-user/{user_id}", status_code=status.HTTP_200_OK)
def delete_user_endpoint(user_id:int, db: Session = Depends(get_db), userauth: UserModel = Depends(is_authenticated)):
    return controller.delete_user(user_id, db)

@user_router.get("/get-user/{user_id}", response_model=UserResponseSchema, status_code=status.HTTP_200_OK)
def get_user_by_id_endpoint(user_id:int, db: Session = Depends(get_db), userauth: UserModel = Depends(is_authenticated)):
    return controller.get_user_by_id(user_id, db)

@user_router.put("/update-user/{user_id}", response_model=UserResponseSchema, status_code=status.HTTP_200_OK)
def update_user_endpoint(user_id:int, user: UserSchema, db: Session = Depends(get_db), userauth: UserModel = Depends(is_authenticated)):
    return controller.update_user(user_id, user, db)   

@user_router.patch("/patch-user/{user_id}", response_model=UserResponseSchema, status_code=status.HTTP_200_OK)
def update_user_partial_endpoint(user_id:int, user: UserPartialUpdateSchema, db: Session = Depends(get_db), userauth: UserModel = Depends(is_authenticated)):
    return controller.update_user_partial(user_id, user, db)   

@user_router.post("/login", status_code=status.HTTP_200_OK)
def login_user_endpoint(user: LoginSchema, db: Session = Depends(get_db)):
    return controller.login_user(user, db)

@user_router.get("/is_authenticated", response_model=UserResponseSchema, status_code=status.HTTP_200_OK)
def is_authenticated_endpoint(request: Request, db: Session = Depends(get_db)):
    return controller.is_authenticated(request, db)