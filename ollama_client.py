import requests


class OllamaClient:
    def __init__(self, base_url: str, model: str, temperature: float = 0.6) -> None:
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.temperature = temperature
        self.session = requests.Session()

    def check_connection(self) -> bool:
        try:
            response = self.session.get(f"{self.base_url}/api/tags", timeout=5)
            response.raise_for_status()
            return True
        except requests.RequestException:
            return False

    def chat(self, messages: list[dict[str, str]]) -> str:
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {"temperature": self.temperature},
        }
        try:
            response = self.session.post(
                f"{self.base_url}/api/chat",
                json=payload,
                timeout=(10, 300),
            )
            response.raise_for_status()
            data = response.json()
            return data.get("message", {}).get("content", "").strip()
        except requests.Timeout as exc:
            raise RuntimeError("O Ollama demorou demais para responder.") from exc
        except requests.ConnectionError as exc:
            raise RuntimeError(
                "Não foi possível conectar ao Ollama. Verifique se ele está aberto."
            ) from exc
        except requests.HTTPError as exc:
            detail = exc.response.text[:500] if exc.response is not None else str(exc)
            raise RuntimeError(f"Erro na API do Ollama: {detail}") from exc
        except (ValueError, requests.RequestException) as exc:
            raise RuntimeError(f"Falha ao processar a resposta do Ollama: {exc}") from exc
