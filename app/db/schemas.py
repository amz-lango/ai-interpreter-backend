"""Pydantic schemas for API requests and responses."""

from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel, Field, ConfigDict, EmailStr

from .models import UserRole


# User schemas
class UserCreate(BaseModel):
    """Schema for creating a user."""
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr = Field(min_length=3, max_length=254)
    password: str = Field(min_length=6, max_length=128)
    role: UserRole = UserRole.USER
    gender: Optional[str] = Field(default=None, max_length=20)
    preferred_lang: Optional[str] = Field(default="en", max_length=10)


class UserRegister(BaseModel):
    """Schema for user registration."""
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr = Field(min_length=3, max_length=254)
    password: str = Field(min_length=6, max_length=128)
    role: UserRole = UserRole.USER
    gender: Optional[str] = Field(default=None, max_length=20)
    preferred_lang: Optional[str] = Field(default="en", max_length=10)


class UserResponse(BaseModel):
    """Schema for user response."""
    id: str
    name: str
    role: UserRole
    email: str
    gender: Optional[str]
    preferred_lang: Optional[str]
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
        json_encoders={
            datetime: lambda dt: dt.isoformat() if dt else None
        }
    )


class LoginRequest(BaseModel):
    """Schema for login request."""
    email: EmailStr = Field(min_length=3, max_length=254)
    password: str = Field(min_length=6, max_length=128)


class AuthResponse(BaseModel):
    """Schema for authentication response."""
    user: UserResponse
    token: str


# Code session schemas
class CodeSessionCreate(BaseModel):
    """Schema for creating a code session."""
    title: Optional[str] = Field(default=None, max_length=200)
    language: str = Field(min_length=1, max_length=50)
    code: Optional[str] = None


class CodeSessionUpdate(BaseModel):
    """Schema for updating a code session."""
    title: Optional[str] = Field(default=None, max_length=200)
    language: Optional[str] = Field(default=None, min_length=1, max_length=50)
    code: Optional[str] = None
    output: Optional[str] = None
    status: Optional[str] = Field(default=None, max_length=20)


class CodeSessionResponse(BaseModel):
    """Schema for code session response."""
    id: str
    user_id: str
    title: Optional[str]
    language: str
    code: Optional[str]
    output: Optional[str]
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
        json_encoders={
            datetime: lambda dt: dt.isoformat() if dt else None
        }
    )


class CodeExecutionRequest(BaseModel):
    """Schema for code execution request."""
    code: str = Field(min_length=1)
    language: str = Field(min_length=1, max_length=50)


class CodeExecutionResponse(BaseModel):
    """Schema for code execution response."""
    output: str
    status: str  # success, error
    execution_time_ms: Optional[int] = None
