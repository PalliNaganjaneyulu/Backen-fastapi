from pydantic import BaseModel, ConfigDict


class UserSchema(BaseModel):
    username: str
    email: str
    password: str


class UserResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    email: str
    user_id: int | None = 0

class UserUpdateSchema(BaseModel):
    username: str | None = None
    email: str | None = None
    password: str | None = None
class UserPartialUpdateSchema(BaseModel):
    username: str | None = None
    email: str | None = None
    password: str | None = None 

class LoginSchema(BaseModel):
    username: str
    password: str