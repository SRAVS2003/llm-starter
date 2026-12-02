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
