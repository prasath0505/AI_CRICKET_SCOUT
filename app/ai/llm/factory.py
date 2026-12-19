from functools import lru_cache

from langchain_anthropic import ChatAnthropic
from langchain_core.language_models import BaseChatModel

from app.core.config import get_settings


@lru_cache
def get_llm() -> BaseChatModel:

    settings = get_settings()

    if settings.llm_provider == "anthropic":

        return ChatAnthropic(
            model=settings.llm_model,
            api_key=settings.anthropic_api_key.get_secret_value(),
            # temperature=settings.llm_temperature,
            max_tokens=settings.llm_max_tokens,
            timeout=settings.llm_timeout,
            max_retries=2
        )

    raise ValueError(
        f"Unsupported LLM provider: {settings.llm_provider}"
    )