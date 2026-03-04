from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_name: str

    class Config:
        env_file = ".env"

setting = Settings()
        

