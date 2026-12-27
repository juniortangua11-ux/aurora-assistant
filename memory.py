import json
from pathlib import Path
from typing import Any


class LocalMemory:
    """Armazena memória e histórico somente em arquivos locais."""

    def __init__(self, data_dir: Path, enabled: bool = True) -> None:
        self.data_dir = data_dir
        self.enabled = enabled
        self.memory_file = data_dir / "memory.json"
        self.history_file = data_dir / "history.json"
        self.data_dir.mkdir(parents=True, exist_ok=True)

    def _read(self, path: Path, default: Any) -> Any:
        if not self.enabled or not path.exists():
            return default
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return default

    def _write(self, path: Path, value: Any) -> None:
        if self.enabled:
            path.write_text(
                json.dumps(value, ensure_ascii=False, indent=2),
                encoding="utf-8"
            )

    def get_memories(self) -> list[str]:
        return self._read(self.memory_file, [])

    def remember(self, text: str) -> None:
        if not self.enabled:
            return
        memories = self.get_memories()
        memories.append(text.strip())
        self._write(self.memory_file, memories)

    def clear_memories(self) -> None:
        if self.enabled:
            self._write(self.memory_file, [])

    def get_history(self) -> list[dict[str, str]]:
        return self._read(self.history_file, [])

    def save_history(self, history: list[dict[str, str]]) -> None:
        self._write(self.history_file, history)
