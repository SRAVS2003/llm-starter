"""Chat CLI."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel

from src.chat import chat_completion
from src.client import build_client
from src.config import get_settings

console = Console()
HELP = """
Commands:
  /exit, /quit  - leave the chat
  /clear        - reset conversation
  /help         - show this help
"""


def main() -> None:
    settings = get_settings()
    try:
        client = build_client(settings)
    except ValueError as exc:
        console.print(f"[red]{exc}[/red]")
        console.print("See README.md for setup.")
        sys.exit(1)

    console.print(
        Panel(
            f"Provider: [bold]{settings.provider}[/bold] | Model: [bold]{settings.model}[/bold]",
            title="LLM Starter",
            border_style="cyan",
        )
    )
    console.print(HELP.strip())

    history: list[dict[str, str]] = [
        {"role": "system", "content": settings.system_prompt},
    ]
    while True:
    try:
        user_input = console.input("[bold green]You:[/bold green] ").strip()
    except (EOFError, KeyboardInterrupt):
        console.print("\nBye!")
        break

    if not user_input:
        continue

    cmd = user_input.lower()
    if cmd in ("/exit", "/quit"):
        console.print("Bye!")
        break
    if cmd in ("/clear",):
        history = [{"role": "system", "content": settings.system_prompt}]
        console.print("[dim]Conversation cleared.[/dim]")
        continue
    if cmd == "/help":
        console.print(HELP.strip())
        continue

    history.append({"role": "user", "content": user_input})
    console.print("[bold blue]Assistant:[/bold blue] ", end="")
    try:
        text = chat_completion(client, settings, history, stream=True)
    except Exception as exc:
        console.print(f"\n[red]Error: {exc}[/red]")
        history.pop()
        continue

    if text:
        history.append({"role": "assistant", "content": text})
        console.print()
        console.print(Panel(Markdown(text), border_style="blue"))

if __name__ == "__main__":
    main()
