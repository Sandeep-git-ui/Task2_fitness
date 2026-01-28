"""
Pydantic schemas for user and authentication
"""
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    email: EmailStr
    username: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserCreate(UserBase):
    password: str
    confirm_password: Optional[str] = None


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    username: Optional[str] = None
    daily_step_goal: Optional[int] = None
    daily_calorie_goal: Optional[int] = None


class User(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    daily_step_goal: int
    daily_calorie_goal: int

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: Optional[str] = None
