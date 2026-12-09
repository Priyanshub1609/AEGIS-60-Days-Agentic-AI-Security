
# AEGIS Intelligent Memory Engine

## Overview

The AEGIS Intelligent Memory Engine is a persistent,
semantic memory system built using Python.

It allows AEGIS to store information, generate text
embeddings, retrieve relevant memories and build
context for intelligent AI interactions.

## Features

- Persistent memory storage using SQLite
- Text embeddings using Sentence Transformers
- Semantic similarity search
- Context generation
- Memory creation, retrieval, updating and deletion
- SQL injection protection through parameterized queries
- Untrusted-memory context annotation
- Automated unit and security tests

## Technology Stack

- Python
- SQLite
- Sentence Transformers
- all-MiniLM-L6-v2
- NumPy
- Scikit-learn
- unittest

## Project Structure

```text
AEGIS-Intelligent-Memory-Engine/
├── main.py
├── config.py
├── storage_engine.py
├── embedding_engine.py
├── retrieval_engine.py
├── context_builder.py
├── memory_manager.py
├── requirements.txt
├── README.md
├── data/
└── tests/
```

## Installation

Clone the repository and install dependencies:

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Security

The project includes:
- Parameterized SQL queries
- Memory poisoning awareness
- Untrusted-memory context annotation
- Memory deletion verification

Authentication and per-user authorization
are not yet implemented.

## Project Information

Project: AEGIS Intelligent Memory Engine
Version: 1.0
Creator: Priyanshu
Challenge: 60-Day Agentic AI & Security Challenge
Day: 05
