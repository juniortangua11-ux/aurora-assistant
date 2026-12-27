import json
import os
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = PROJECT_ROOT / "config.json"


def load_config() -> dict[str, Any]:
    """Carrega config.json e aplica a variável opcional OLLAMA_BASE_URL."""
    if not CONFIG_PATH.exists():
        raise FileNotFoundError(f"Arquivo de configuração não encontrado: {CONFIG_PATH}")

    with CONFIG_PATH.open("r", encoding="utf-8") as file:
        config = json.load(file)

    config["ollama_url"] = os.getenv("OLLAMA_BASE_URL", config.get(
        "ollama_url", "http://127.0.0.1:11434"
    )).rstrip("/")
    config.setdefault("model", "qwen3.5:4b")
    config.setdefault("temperature", 0.6)
    config.setdefault("memory_enabled", True)
    config.setdefault("history_limit", 20)
    config.setdefault("system_prompt", "Você é Aurora, um assistente útil.")
    return config
