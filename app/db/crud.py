"""CRUD operations for database models."""

from typing import List, Optional
from datetime import datetime

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc

from .models import User, CodeSession
from .schemas import UserCreate, UserRegister, CodeSessionCreate
from ..core.security import generate_user_id


class UserCRUD:
    """CRUD operations for User model."""
    
    @staticmethod
    async def create(session: AsyncSession, user_data: UserRegister, password_hash: str) -> User:
        """Create a new user."""
        user = User(
            id=generate_user_id(),
            name=user_data.name,
            email=user_data.email,
            password_hash=password_hash,
            role=user_data.role,
            gender=user_data.gender,
            preferred_lang=user_data.preferred_lang
        )
        session.add(user)
        await session.commit()
        await session.refresh(user)
        return user
    
    @staticmethod
    async def get_by_id(session: AsyncSession, user_id: str) -> Optional[User]:
        """Get user by ID."""
        result = await session.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()
    
    @staticmethod
    async def get_by_email(session: AsyncSession, email: str) -> Optional[User]:
        """Get user by email."""
        result = await session.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()
    
    @staticmethod
    async def get_all(session: AsyncSession) -> List[User]:
        """Get all users."""
        result = await session.execute(select(User).order_by(User.created_at.desc()))
        return list(result.scalars().all())
    
    @staticmethod
    async def update(session: AsyncSession, user_id: str, **kwargs) -> Optional[User]:
        """Update user."""
        result = await session.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        
        if user:
            for key, value in kwargs.items():
                if hasattr(user, key):
                    setattr(user, key, value)
            user.updated_at = datetime.utcnow()
            await session.commit()
            await session.refresh(user)
        
        return user
    
    @staticmethod
    async def delete(session: AsyncSession, user_id: str) -> bool:
        """Delete user."""
        result = await session.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        
        if user:
            await session.delete(user)
            await session.commit()
            return True
        return False


class CodeSessionCRUD:
    """CRUD operations for CodeSession model."""
    
    @staticmethod
    async def create(session: AsyncSession, user_id: str, session_data: CodeSessionCreate) -> CodeSession:
        """Create a new code session."""
        code_session = CodeSession(
            id=generate_user_id(),  # Reusing the ID generator
            user_id=user_id,
            title=session_data.title,
            language=session_data.language,
            code=session_data.code
        )
        session.add(code_session)
        await session.commit()
        await session.refresh(code_session)
        return code_session
    
    @staticmethod
    async def get_by_id(session: AsyncSession, session_id: str) -> Optional[CodeSession]:
        """Get code session by ID."""
        result = await session.execute(select(CodeSession).where(CodeSession.id == session_id))
        return result.scalar_one_or_none()
    
    @staticmethod
    async def get_by_user(session: AsyncSession, user_id: str) -> List[CodeSession]:
        """Get all code sessions for a user."""
        result = await session.execute(
            select(CodeSession)
            .where(CodeSession.user_id == user_id)
            .order_by(desc(CodeSession.updated_at))
        )
        return list(result.scalars().all())
    
    @staticmethod
    async def update(session: AsyncSession, session_id: str, **kwargs) -> Optional[CodeSession]:
        """Update code session."""
        result = await session.execute(select(CodeSession).where(CodeSession.id == session_id))
        code_session = result.scalar_one_or_none()
        
        if code_session:
            for key, value in kwargs.items():
                if hasattr(code_session, key):
                    setattr(code_session, key, value)
            code_session.updated_at = datetime.utcnow()
            await session.commit()
            await session.refresh(code_session)
        
        return code_session
    
    @staticmethod
    async def delete(session: AsyncSession, session_id: str) -> bool:
        """Delete code session."""
        result = await session.execute(select(CodeSession).where(CodeSession.id == session_id))
        code_session = result.scalar_one_or_none()
        
        if code_session:
            await session.delete(code_session)
            await session.commit()
            return True
        return False


# Create CRUD instances
user_crud = UserCRUD()
code_session_crud = CodeSessionCRUD()
