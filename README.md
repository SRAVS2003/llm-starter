# LLM Starter

A small Python project to chat with a large language model from VS Code. It uses the [OpenAI Python SDK](https://github.com/openai/openai-python), which also works with **Ollama** on your machine (no paid API key required).

## Features

- Interactive terminal chat with streaming replies
- Switch between **OpenAI** and **local Ollama**
- VS Code launch configs for debugging
- Ready for GitHub (`.gitignore`, `.env.example`, clear README)

## Prerequisites

- [Python 3.10+](https://www.python.org/downloads/)
- Either an OpenAI API key, or [Ollama](https://ollama.com/) installed locally

## Quick start (VS Code)

1. Open this folder in VS Code: **File → Open Folder → `llm-starter`**
2. Create a virtual environment and install dependencies:

   ```bash
   python -m venv .venv
   ```

   **Windows (PowerShell):**

   ```powershell
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

   **macOS / Linux:**

   ```bash
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. Copy the example env file and add your key (for OpenAI):

   ```bash
   copy .env.example .env
   ```

   Edit `.env` and set `OPENAI_API_KEY`.

4. Run the chat:

   ```bash
   python examples/run_chat.py
   ```

   

## Use Ollama (free, local)

1. Install Ollama and pull a model:

   ```bash
   ollama pull llama3.2
   ```

2. In `.env`:

   ```env
   LLM_PROVIDER=ollama
   LLM_MODEL=llama3.2
   ```

3. Run `python examples/run_chat.py` as above.

## Project layout

```text
llm-starter/
├── main.py                  # Optional: local entry (if present)
├── src/
│   ├── config.py            # Settings from .env
│   ├── client.py            # OpenAI / Ollama client
│   └── chat.py              # Chat completion helper
├── examples/
│   ├── run_chat.py          # Interactive chat CLI (main entry for this repo)
│   └── one_shot.py          # Single API call demo
├── requirements.txt
├── .env.example
└── README.md
```

## Push to GitHub

1. Create a new repository on GitHub (empty, no README).
2. In this folder:

   ```bash
   git init
   git add .
   git commit -m "Initial LLM starter project"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/llm-starter.git
   git push -u origin main
   ```

**Never commit `.env`** — it is listed in `.gitignore`. Only commit `.env.example`.

## Chat commands

| Command   | Action              |
|----------|---------------------|
| `/help`  | Show help           |
| `/clear` | Reset conversation  |
| `/exit`  | Quit                |

## License

MIT — use and modify freely.
