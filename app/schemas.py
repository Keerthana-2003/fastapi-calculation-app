# app/schemas.py
from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=150)
    email: EmailStr
    password: str = Field(..., min_length=6)

class UserRead(BaseModel):
    id: int
    username: str
    email: EmailStr
    created_at: datetime

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class CalculationCreate(BaseModel):
    title: str = Field(..., max_length=255)
    expression: str  # e.g. "2+2" or any expression stored as text

class CalculationRead(BaseModel):
    id: int
    title: str
    expression: str
    result: Optional[str]
    owner_id: int
    created_at: datetime

    class Config:
        orm_mode = True
