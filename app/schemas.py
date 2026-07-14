from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import TaskStatus


# ---------- User schemas ----------
class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    email: EmailStr
    is_active: bool

    class Config:
        from_attributes = True


# ---------- Auth schemas ----------
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ---------- Task schemas ----------
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    status: TaskStatus = TaskStatus.pending


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TaskStatus] = None


class TaskOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    status: TaskStatus
    owner_id: int

    class Config:
        from_attributes = True
