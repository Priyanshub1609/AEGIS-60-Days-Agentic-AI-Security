
# AEGIS Intelligent Tool Calling Engine

## Overview
An intelligent tool-calling system that connects
an LLM with registered Python tools through
controlled execution and input validation.

## Features
- Gemini LLM integration
- Dynamic tool registration
- Calculator tool
- Weather demonstration tool
- Argument validation
- Controlled execution
- Error handling
- Automated unit tests

## Architecture
User Request
    |
Gemini LLM
    |
Tool Selection
    |
Tool Registry
    |
Tool Validator
    |
Tool Executor
    |
Tool Result
    |
LLM Final Response

## Technology Stack
- Python
- Google GenAI SDK
- Gemini API
- python-dotenv
- unittest

## Setup

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies.
4. Configure your Gemini API key in .env.
5. Run the application.

## Run

python chat.py

## Run Tests

python -m unittest discover -s tests -v

## Security
- Validate tool arguments.
- Reject unknown tools.
- Reject invalid operations.
- Keep API credentials outside GitHub.
- Use controlled tool execution.

## Project
AEGIS 60-Day Agentic AI & Security Challenge

Creator: Priyanshu
Version: 1.0
