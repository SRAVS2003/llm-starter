import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    provider: str
    model: str
    api_key: str | None
    base_url: str | None
    system_prompt: str


def get_settings() -> Settings:
    provider = (os.getenv("LLM_PROVIDER") or "openai").strip().lower()
    model = (os.getenv("LLM_MODEL") or "gpt-4o-mini").strip()
    system_prompt = (
        os.getenv("SYSTEM_PROMPT") or "You are a helpful assistant."
    ).strip()

    if provider == "ollama":
        base_url = (
            os.getenv("OLLAMA_BASE_URL") or "http://localhost:11434/v1"
        ).strip()
        return Settings(
            provider=provider,
            model=model,
            api_key="ollama",
            base_url=base_url,
            system_prompt=system_prompt,
        )

    api_key = os.getenv("OPENAI_API_KEY")
    return Settings(
        provider="openai",
        model=model,
        api_key=api_key,
        base_url=None,
        system_prompt=system_prompt,
    )
