from aurora.assistant import AuroraAssistant
from aurora.config import load_config


def main() -> None:
    config = load_config()
    assistant = AuroraAssistant(config)
    assistant.run()


if __name__ == "__main__":
    main()
