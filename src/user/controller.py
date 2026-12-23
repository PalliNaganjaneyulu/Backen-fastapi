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

def get_user_by_id(user_id: int, db: Session):
    user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

def delete_user(user_id: int, db: Session):
    user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    db.delete(user)
    db.commit()                                             
    return {"message": "User deleted successfully"}

def update_user(user_id: int, user: UserSchema, db: Session):
    existing_user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not existing_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    data = user.model_dump()
    existing_user.username = data["username"]
    existing_user.email = data["email"]
    existing_user.password = data["password"]
    
    db.commit()
    db.refresh(existing_user)
    return existing_user  
      
def update_user_partial(user_id: int, user: UserSchema, db: Session):
    existing_user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not existing_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    data = user.model_dump(exclude_unset=True)
    for key, value in data.items():
        setattr(existing_user, key, value)
    
    db.commit()
    db.refresh(existing_user)
    return existing_user    