# Aurora Assistant

Assistente pessoal de IA executado localmente, com Python e Ollama. O projeto prioriza simplicidade, privacidade e possibilidade de expansão.

## Recursos desta versão

- Conversa com modelos locais pelo Ollama.
- Histórico e memória persistidos localmente em arquivos JSON.
- Comandos para consultar e limpar a memória.
- Configuração do endereço do Ollama, modelo e parâmetros.
- Tratamento de erros de conexão e respostas inválidas.
- Nenhuma chave de API é necessária para usar um modelo local.

> Esta é a base inicial funcional do Aurora Assistant. Voz, interface gráfica e automações do sistema ainda não estão implementadas; a estrutura permite adicioná-las em etapas futuras.

## Requisitos

- Windows 10/11, Linux ou macOS.
- Python 3.10 ou superior.
- [Ollama](https://ollama.com/) instalado e em execução.
- Um modelo baixado no Ollama.

Exemplo para baixar um modelo:

```powershell
ollama pull qwen3.5:4b
```

Use o nome exato que aparecer em `ollama list`.

## Instalação no Windows

Abra o PowerShell na pasta do projeto e execute:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Se o PowerShell bloquear a ativação do ambiente virtual, você pode instalar a dependência diretamente:

```powershell
py -m pip install -r requirements.txt
```

## Executar

```powershell
py main.py
```

## Comandos dentro do Aurora

- `/help` — mostra os comandos.
- `/model` — mostra o modelo configurado.
- `/memory` — mostra as memórias salvas.
- `/remember texto` — salva uma informação na memória local.
- `/forget` — apaga a memória persistente.
- `/clear` — limpa a tela.
- `/exit` — encerra o programa.

## Configuração

Edite `config.json`:

- `ollama_url`: endereço da API local do Ollama.
- `model`: nome do modelo instalado.
- `temperature`: criatividade das respostas.
- `system_prompt`: comportamento base do assistente.
- `memory_enabled`: ativa ou desativa a memória persistente.

O padrão é `http://127.0.0.1:11434`.

## Privacidade

- As conversas são enviadas ao servidor Ollama configurado, normalmente na própria máquina.
- A memória e o histórico ficam na pasta `data/`.
- Não coloque senhas, tokens ou informações privadas no GitHub.
- O arquivo `.env` é ignorado pelo Git.
- Antes de publicar, revise os arquivos que serão enviados.

## Estrutura

```text
aurora-assistant/
├── aurora/
│   ├── __init__.py
│   ├── assistant.py
│   ├── config.py
│   ├── memory.py
│   └── ollama_client.py
├── data/
│   └── .gitkeep
├── .env.example
├── .gitignore
├── config.json
├── main.py
├── requirements.txt
└── README.md
```

## Próximas evoluções sugeridas

1. Entrada e saída por voz.
2. Interface gráfica.
3. Ferramentas e automações com permissões explícitas.
4. Sistema de plugins.
5. Testes automatizados e logs configuráveis.

## Licença

Este projeto é distribuído sob a licença MIT. Consulte `LICENSE`.
