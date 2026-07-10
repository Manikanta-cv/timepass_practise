from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

ROOT = Path(__file__).parent.parent.resolve()


class Settings(BaseSettings):
    OPENAI_API_KEY: str
    LLM_API_KEY: str
    CONN_URL: str
    CONN: str
    USERNAME: str
    PASSWORD: str
    DB: str
    DB_STR: str
    SECRET_PASSWORD: str
    NAME: str
    SECRET_KEY: str
    ALGORITHM: str
    CONN_STR: str
    model_config = SettingsConfigDict(
        env_file=ROOT / ".env",
        case_sensitive=True,
        env_file_encoding="utf-8",
        extra="ignore",
    )
