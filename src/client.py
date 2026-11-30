from openai import OpenAI

from src.config import Settings, get_settings


def build_client(settings: Settings | None = None) -> OpenAI:
    cfg = settings or get_settings()

    if cfg.provider == "ollama":
        return OpenAI(base_url=cfg.base_url, api_key=cfg.api_key)

    if not cfg.api_key:
        raise ValueError(
            "OPENAI_API_KEY is missing. Copy .env.example to .env and add your key."
        )

    return OpenAI(api_key=cfg.api_key)
