from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "HR AI Agent Platform"
    API_V1_STR: str = "/api/v1"
    
    # Database
    POSTGRES_SERVER: str = "localhost"
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "password"
    POSTGRES_DB: str = "hr_platform"
    DATABASE_URL: Optional[str] = None

    # LLM
    GROQ_API_KEY: Optional[str] = None
    
    class Config:
        case_sensitive = True
        env_file = ".env"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if not self.DATABASE_URL:
             # Fallback to SQLite for local demo if no Postgres URL is set
             self.DATABASE_URL = "sqlite+aiosqlite:///./hr_platform.db"

settings = Settings()
