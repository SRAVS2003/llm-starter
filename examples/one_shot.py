"""Single prompt — useful for quick tests without the interactive CLI."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.chat import chat_completion
from src.client import build_client
from src.config import get_settings


def main() -> None:
    settings = get_settings()
    client = build_client(settings)
    messages = [
        {"role": "system", "content": settings.system_prompt},
        {
            "role": "user",
            "content": "Explain what a large language model is in two sentences.",
        },
    ]
    reply = chat_completion(client, settings, messages, stream=False)
    print(reply)


if __name__ == "__main__":
    main()
