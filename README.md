# LangPath

LangPath is a CLI tool that allows natural language navigation through a Python codebase using semantic embeddings. It indexes your code and lets you search functions or modules by description.

## Features

- Vector embedding of Python files using SentenceTransformers
- Cosine similarity matching
- Command-line interface for semantic search
- Automatically indexes your codebase on first run

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py explore "function to charge a customer"
```

## Example Output

```
✅ Found: src/payment.py
```
