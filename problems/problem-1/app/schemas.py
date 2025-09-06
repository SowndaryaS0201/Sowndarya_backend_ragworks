from pydantic import BaseModel
from datetime import datetime

# ---- Users ----
class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    created_at: datetime
    message: str  # custom success message

    model_config = {"from_attributes": True}

# ---- Tasks ----
class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    status: str = "pending"
    due_date: str | None = None
    user_id: int

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    status: str
    due_date: str | None
    user_id: int
    created_at: datetime
    message: str  # custom success message

    model_config = {"from_attributes": True}
