"""Application configuration."""

import json
from typing import List, Optional

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""

    # Database
    database_url: str = "sqlite+aiosqlite:///./ai_interpreter.db"
    
    # Server
    app_host: str = "127.0.0.1"
    app_port: int = 8000
    
    # CORS
    cors_origins: str = '["http://localhost:3000"]'
    
    # Authentication
    auth_secret_key: str = "your-secret-key-change-in-production"
    auth_token_expire_minutes: int = 60 * 24 * 7  # 7 days
    
    # Logging
    log_level: str = "INFO"

    @property
    def cors_origins_list(self) -> List[str]:
        """Parse CORS origins from JSON string."""
        try:
            return json.loads(self.cors_origins)
        except json.JSONDecodeError:
            return ["http://localhost:3000"]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Global settings instance
settings = Settings()
