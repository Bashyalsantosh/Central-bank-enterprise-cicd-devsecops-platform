
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "NRB Banking API"
    app_version: str = "1.0.0"
    environment: str = "development"

    database_url: str = (
        "postgresql+psycopg://banking_user:"
        "local_lab_only_change_me@localhost:5432/banking_db"
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
