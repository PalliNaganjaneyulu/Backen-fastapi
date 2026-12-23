from fastapi import HTTPException
from sqlalchemy.orm import Session  
from src.user.model import UserModel
from src.user.dtos import UserSchema, UserResponseSchema



def create_user(user: UserSchema, db: Session,):
    data = user.model_dump()
    db_user = UserModel(username=data["username"], email=data["email"], password=data["password"])  
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_all_users(db: Session):
    users = db.query(UserModel).all()
    return users    
