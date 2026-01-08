from datetime import date
from pydantic import BaseModel, EmailStr
from app.schemas.post import PostOut


class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserUpdate(BaseModel):
    username: str | None = None
    email: EmailStr | None = None
    phone: str | None = None
    gender: str | None = None
    birthday: date | None = None
    address: str | None = None

class UserOut(UserBase):
    id: int
    role: str
    is_active: bool
    phone: str | None = None
    gender: str | None = None
    birthday: date | None = None
    address: str | None = None
    posts: list[PostOut] = []

    class Config:
        from_attributes = True 

class AdminCreate(UserBase):
    username: str
    email: EmailStr
    password: str
    role: str = "user"