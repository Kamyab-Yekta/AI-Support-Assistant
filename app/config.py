import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME = "AI Support API"
    VERSION = "1.0.0"
    API_V1_STR = "/api/v1"
    
    # Database
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/ai_support_db")
    
    # OpenAI
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
    
    # Security
    SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-here")
    ALGORITHM = "HS256"
    
    # API Keys (for clients)
    API_KEYS = {
        "client_1": "client_1_secret_key",
        "client_2": "client_2_secret_key"
    }

settings = Settings()