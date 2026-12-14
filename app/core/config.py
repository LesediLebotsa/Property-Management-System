from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str= "Lebotsa Property Management System"
    APP_VERSION: str= "1.0.0"
    DEBUG: bool= True

    DATABASE_URI: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding= "utf-8",
        case_sensitive= True
    )

settings = Settings()