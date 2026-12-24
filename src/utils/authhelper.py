from fastapi import Request, HTTPException, status, Depends
from sqlalchemy.orm import Session  
from datetime import datetime, timezone
from src.user.model import UserModel
from src.utils.settings import settings
from src.utils.db import get_db
import jwt

def is_authenticated(request: Request, db: Session = Depends(get_db)):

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