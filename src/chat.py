from collections.abc import Sequence

from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam

from src.config import Settings


def chat_completion(
    client: OpenAI,
    settings: Settings,
    messages: Sequence[ChatCompletionMessageParam],
    *,
    stream: bool = False,
) -> str | None:
    if stream:
        stream_resp = client.chat.completions.create(
            model=settings.model,
            messages=list(messages),
            stream=True,
        )
        parts: list[str] = []
        for chunk in stream_resp:
            delta = chunk.choices[0].delta.content or ""
            parts.append(delta)
            print(delta, end="", flush=True)
        print()
        return "".join(parts)

    response = client.chat.completions.create(
        model=settings.model,
        messages=list(messages),
    )
    return response.choices[0].message.content or ""
