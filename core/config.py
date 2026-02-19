"""Core configuration settings - Gemini Free Version."""
import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    # GitLab
    gitlab_token: str = os.getenv("GITLAB_TOKEN", "")
    project_id: str = os.getenv("PROJECT_ID", "")
    gitlab_url: str = os.getenv("GITLAB_URL", "https://gitlab.com")
    
    # Google Gemini (FREE!)
    google_api_key: str = os.getenv("GOOGLE_API_KEY", "")
    gemini_model: str = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
    
    # Database
    database_url: str = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./ci_rca.db")
    
    # App
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    
    @property
    def api_base(self):
        return f"{self.gitlab_url}/api/v4"
    
    @property
    def gitlab_headers(self):
        return {"PRIVATE-TOKEN": self.gitlab_token}

settings = Settings()
