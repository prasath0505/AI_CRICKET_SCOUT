from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    llm_provider: str = "anthropic"
    anthropic_api_key: SecretStr

    llm_model: str
    # llm_temperature: float = 0.2
    llm_max_tokens: int = 1024
    llm_timeout: int = 30

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()