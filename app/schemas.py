"""Pydantic schemas for request and response validation."""
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    """Base schema for user data."""
    name: str
    email: EmailStr
    phone_number: Optional[str] = None
    address: Optional[str] = None

class UserCreate(UserBase):
    """Schema for creating a new user."""
    pass

class UserUpdate(BaseModel):
    """Schema for updating an existing user."""
    name: Optional[str]
    email: Optional[EmailStr]
    phone_number: Optional[str]
    address: Optional[str]

class UserResponse(UserBase):
    """Schema for returning user data."""
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
