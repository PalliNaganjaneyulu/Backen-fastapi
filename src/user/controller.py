from fastapi import HTTPException, status, Request, BackgroundTasks
from sqlalchemy.orm import Session  
from src.user.model import UserModel
from src.user.dtos import UserSchema, UserResponseSchema, UserPartialUpdateSchema
from pwdlib import PasswordHash
from src.utils.settings import settings
from datetime import datetime, timedelta
import jwt
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError
from src.utils.mail import send_email



password_hasher = PasswordHash.recommended()

def get_password_hash(password):
    return password_hasher.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hasher.verify(plain_password, hashed_password)


async def create_user(user: UserSchema, db: Session, bg_task: BackgroundTasks):
    is_user = db.query(UserModel).filter((UserModel.username == user.username) | (UserModel.email == user.email)).first()
    if is_user:
        raise HTTPException(status_code=400, detail="Username or email already exists") 
    
    hashed_password = get_password_hash(user.password)
    
    
    data = user.model_dump()
    db_user = UserModel(username=data["username"], email=data["email"], password=hashed_password)  
    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    # send email registraion 
    # res =await send_email([user.email])
    # print("res...",res)
    bg_task.add_task(send_email, [user.email])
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

    existing_user = db.query(UserModel).filter(
        UserModel.id == user_id
    ).first()

    if not existing_user:
        raise HTTPException(status_code=404, detail="User not found")

    data = user.model_dump()

    existing_user.username = data["username"]
    existing_user.email = data["email"]
    existing_user.password = get_password_hash(data["password"])

    db.commit()
    db.refresh(existing_user)

    return existing_user
    
def update_user_partial(user_id: int, user: UserPartialUpdateSchema, db: Session):
    existing_user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not existing_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    data = user.model_dump(exclude_unset=True)
    for key, value in data.items():
        setattr(existing_user, key, value)
    
    db.commit()
    db.refresh(existing_user)
    return existing_user    

def login_user(user: LoginSchema, db: Session):
    # return {"message": "Login functionality is not implemented yet."}
    userdata = db.query(UserModel).filter(UserModel.username == user.username).first()
    if not userdata:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are not authorized to access this resource")

    if not verify_password(user.password, userdata.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials You entered Wrong password")

    exp_time = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    print(exp_time)

    token = jwt.encode({"user_id": userdata.id, "user_name": userdata.username, "exp": exp_time}, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

    return {"token": token}


# def is_authenticated(request: Request, db: Session):
#     token = request.headers.get("authorization")
#     token = token.split(" ")[1] if token else None
#     if not token:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are not authorized to access this resource")  
    
#     data = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])

#     user_id = data.get("user_id")
#     exp_time = data.get("exp")

#     current_time = datetime.utcnow().timestamp()
#     if current_time > exp_time:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token has expired. Please log in again.") 
    
#     user = db.query(UserModel).filter(UserModel.id == user_id).first()
#     if not user:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found. Please log in again.")

#     return user



def is_authenticated(request: Request, db: Session):

    token = request.headers.get("authorization")

    token = token.split(" ")[1] if token else None

    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="You are not authorized to access this resource"
        )

    try:
        data = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )

    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired. Please log in again."
        )

    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token. Please log in again."
        )

    user_id = data.get("user_id")

    user = db.query(UserModel).filter(
        UserModel.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found. Please log in again."
        )

    return user