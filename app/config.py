from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_username: str
    database_password: str
    database_hostname: str
    database_port: str
    database_name: str
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int

    model_config = SettingsConfigDict(env_file=Path(__file__).with_name(".env"))


# BaseSettings loads required fields from the environment and app/.env.
settings = Settings()  # pyright: ignore[reportCallIssue]
