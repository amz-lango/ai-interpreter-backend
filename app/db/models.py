"""Database models using SQLAlchemy."""

from datetime import datetime
from enum import Enum
from typing import Optional

from sqlalchemy import Column, String, DateTime, ForeignKey, Integer, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from sqlalchemy.types import Enum as SQLEnum

Base = declarative_base()


class UserRole(str, Enum):
    """User roles."""
    USER = "user"
    ADMIN = "admin"
    PATIENT = "patient"


class User(Base):
    """User model."""
    __tablename__ = "user"
    
    id = Column(String, primary_key=True)
    name = Column(String(100), nullable=False)
    role = Column(SQLEnum(UserRole), nullable=False, default=UserRole.USER)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    gender = Column(String(20), nullable=True)
    preferred_lang = Column(String(10), nullable=True, default="en")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    profile = relationship("UserProfile", back_populates="user", uselist=False)


class UserProfile(Base):
    """Authentication profile for a user (email + password)."""
    __tablename__ = "user_profile"

    # Use user_id as the primary key for 1:1 relation
    user_id = Column(String, ForeignKey("user.id"), primary_key=True)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationship
    user = relationship("User", back_populates="profile", uselist=False)

class CodeSession(Base):
    """Code execution session model."""
    __tablename__ = "code_session"
    
    id = Column(String, primary_key=True)
    user_id = Column(String, ForeignKey("user.id"), nullable=False)
    title = Column(String(200), nullable=True)
    language = Column(String(50), nullable=False)
    code = Column(Text, nullable=True)
    output = Column(Text, nullable=True)
    status = Column(String(20), nullable=False, default="active")  # active, completed, error
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User")
