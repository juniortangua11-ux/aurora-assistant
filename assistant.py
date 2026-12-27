import os
from pathlib import Path
from typing import Any

from aurora.memory import LocalMemory
from aurora.ollama_client import OllamaClient


class AuroraAssistant:
    def __init__(self, config: dict[str, Any]) -> None:
        self.config = config
        self.client = OllamaClient(
            config["ollama_url"],
            config["model"],
            float(config["temperature"]),
        )
        data_dir = Path(__file__).resolve().parent.parent / "data"
        self.memory = LocalMemory(data_dir, bool(config["memory_enabled"]))
        self.history = self.memory.get_history()
        self.history_limit = int(config["history_limit"])

    def _messages(self, user_text: str) -> list[dict[str, str]]:
        system_prompt = self.config["system_prompt"]
        memories = self.memory.get_memories()
        if memories:
            system_prompt += "\n\nInformações que o usuário salvou na memória local:\n"
            system_prompt += "\n".join(f"- {item}" for item in memories)

        recent = self.history[-self.history_limit:]
        return (
            [{"role": "system", "content": system_prompt}]
            + recent
            + [{"role": "user", "content": user_text}]
        )

    def _save_exchange(self, user_text: str, answer: str) -> None:
        self.history.extend([
            {"role": "user", "content": user_text},
            {"role": "assistant", "content": answer},
        ])
        self.history = self.history[-(self.history_limit * 2):]
        self.memory.save_history(self.history)

    def _help(self) -> None:
        print("\nComandos disponíveis:")
        print("  /help       Mostra esta ajuda")
        print("  /model      Mostra o modelo configurado")
        print("  /memory     Lista as memórias salvas")
        print("  /remember   Salva um texto na memória: /remember texto")
        print("  /forget     Apaga todas as memórias salvas")
        print("  /clear      Limpa a tela")
        print("  /exit       Encerra o Aurora\n")

    def run(self) -> None:
        print("\n" + "=" * 48)
        print("             AURORA ASSISTANT")
        print("=" * 48)
        print(f"Modelo: {self.client.model}")
        print(f"Ollama: {self.client.base_url}")
        if not self.client.check_connection():
            print("\nNão consegui acessar o Ollama.")
            print("Abra o Ollama e confirme se o serviço está em execução.")
            print("Depois execute novamente: py main.py\n")
            return

        print("Conectado ao Ollama. Digite /help para ver os comandos.")
        print("Digite /exit para sair.\n")

        while True:
            try:
                user_text = input("Você: ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nAurora encerrado.")
                break

            if not user_text:
                continue

            command = user_text.lower()
            if command in ("/exit", "/quit", "sair"):
                print("Aurora: Até a próxima!")
                break
            if command == "/help":
                self._help()
                continue
            if command == "/model":
                print(f"Modelo configurado: {self.client.model}\n")
                continue
            if command == "/memory":
                memories = self.memory.get_memories()
                if memories:
                    print("\nMemórias salvas:")
                    for index, item in enumerate(memories, 1):
                        print(f"{index}. {item}")
                else:
                    print("\nNenhuma memória salva.")
                print()
                continue
            if command.startswith("/remember "):
                value = user_text[len("/remember "):].strip()
                if value:
                    self.memory.remember(value)
                    print("Aurora: Informação salva na memória local.\n")
                else:
                    print("Uso: /remember texto que deseja salvar\n")
                continue
            if command == "/forget":
                self.memory.clear_memories()
                print("Aurora: Memórias apagadas.\n")
                continue
            if command == "/clear":
                os.system("cls" if os.name == "nt" else "clear")
                continue

            try:
                answer = self.client.chat(self._messages(user_text))
                if not answer:
                    answer = "O modelo retornou uma resposta vazia."
                print(f"\nAurora: {answer}\n")
                self._save_exchange(user_text, answer)
            except RuntimeError as error:
                print(f"\nAurora: {error}\n")
