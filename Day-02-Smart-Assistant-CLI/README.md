
# AEGIS Smart Assistant v1.0

A modular Python-based AI assistant with CLI interaction,
external API integration, secure configuration and
structured response handling.

## Features
- Interactive command-line interface
- Command processing
- REST API integration
- JSON response extraction
- Environment-based configuration
- HTTP error and timeout handling
- Automated unit testing

## Project Structure

```text
Day-02-Smart-Assistant-CLI/
├── main.py
├── assistant.py
├── api_client.py
├── api_learning.py
├── config.py
├── response_handler.py
├── tests/
├── .env
├── .gitignore
└── pyproject.toml
```

## Installation

Install dependencies using uv:

```bash
uv sync
```

## Run AEGIS

```bash
uv run python main.py
```

## Available Commands

- hello
- status
- help
- fetch post 1
- exit

## Testing

```bash
uv run --active python -m unittest discover -s tests -v
```

## Version

AEGIS 1.0

Creator: Priyanshu
