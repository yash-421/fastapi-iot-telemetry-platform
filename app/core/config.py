import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    DATABASE_NAME: str = os.getenv("DATABASE_NAME", "telemetry")
    DATABASE_USER: str = os.getenv("DATABASE_USER", "postgres")
    DATABASE_PASSWORD: str = os.getenv("DATABASE_PASSWORD", "adg201yash")
    DATABASE_HOST: str = os.getenv("DATABASE_HOST", "db")
    DATABASE_PORT: int = int(os.getenv("DATABASE_PORT", 5432))
    
settings = Settings()
