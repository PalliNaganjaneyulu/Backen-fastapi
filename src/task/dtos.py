from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime


class TaskSchema(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False


class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime
    updated_at: datetime
    user_id: int | None = 0