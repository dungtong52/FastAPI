from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+psycopg2://postgres:12345678@localhost:5432/bai1_db"

settings = Settings()

