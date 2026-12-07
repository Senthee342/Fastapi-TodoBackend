from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DB_URL: str
    DEBUG: bool = False
    APP_NAME: str = "Todo App"

    model_config = SettingsConfigDict(env_file=".env")
    pass 

settings = Settings()