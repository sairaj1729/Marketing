from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # MongoDB Configuration
    MONGODB_URL: str = "mongodb://localhost:27017"
    MONGODB_DATABASE: str = "linkedin_marketing"
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # LinkedIn API
    LINKEDIN_CLIENT_ID: Optional[str] = None
    LINKEDIN_CLIENT_SECRET: Optional[str] = None
    
    # AI Service
    AI_API_KEY: Optional[str] = None
    AI_MODEL: str = "gpt-4"
    
    # Frontend URL for CORS
    FRONTEND_URL: str = "http://localhost:8080"
    
    class Config:
        env_file = ".env"

settings = Settings()