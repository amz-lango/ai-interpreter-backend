"""Database base configuration."""

from .models import Base, User, CodeSession

# This will be used by Alembic for auto-generation
__all__ = ["Base", "User", "CodeSession"]
