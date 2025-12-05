"""
Application configuration loader with environment injection support
"""
from pydantic_settings import BaseSettings
from typing import List
from pathlib import Path


class Settings(BaseSettings):
    """Application settings from environment variables
    
    Loads from:
    1. .env.local (development)
    2. .env (fallback)
    3. Environment variables
    
    Priority: Env vars > .env.local > .env > defaults
    """
    
    # Database
    DATABASE_URL: str
    
    # JWT
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Server
    DEBUG: bool = False
    SERVER_HOST: str = "0.0.0.0"
    SERVER_PORT: int = 8000
    
    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000"]
    
    # Environment
    ENVIRONMENT: str = "development"
    API_BASE_URL: str = "http://localhost:8000"
    
    class Config:
        # Try .env.local first (development), then .env (shared)
        env_file = ".env.local"
        case_sensitive = True
        
        @staticmethod
        def settings_customise_sources(
            settings_cls,
            init_settings,
            env_settings,
            dotenv_settings,
            file_secret_settings,
        ):
            # Load from .env.local first
            local_env_path = Path(".env.local").resolve()
            if local_env_path.exists():
                dotenv_settings = settings_cls.Settings.model_validate(
                    BaseSettings.read_env_files(local_env_path)
                )
            
            # Then from .env
            env_path = Path(".env").resolve()
            if env_path.exists():
                env_settings = settings_cls.Settings.model_validate(
                    BaseSettings.read_env_files(env_path)
                )
            
            return (
                init_settings,
                dotenv_settings,
                env_settings,
                file_secret_settings,
            )


# Load settings
settings = Settings()


# Debug output to verify environment is loaded
if settings.DEBUG:
    print(f"✓ Configuration loaded")
    print(f"  Environment: {settings.ENVIRONMENT}")
    print(f"  Database: {settings.DATABASE_URL[:30]}...")
    print(f"  Debug mode: {settings.DEBUG}")
    print(f"  CORS origins: {len(settings.CORS_ORIGINS)} configured")
