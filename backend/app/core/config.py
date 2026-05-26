from pydantic_settings import BaseSettings
from dotenv import load_dotenv
load_dotenv()

class Settings(BaseSettings):
    PROJECT_NAME: str = "Carbyn AI Assistant"
    VERSION: str = "1.0.0"
    GEMINI_API_KEY: str=""
    CHROMA_DB_PATH: str = "./app/database/chroma_db"
    class config:
        env_file = ".env"
settings = Settings()