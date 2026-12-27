# Citely

Ask questions about the FastAPI documentation and get answers with links to the exact sections.

## How it works

```
sitemap -> scrape -> split by heading -> embed (ChromaDB) -> retrieve top 4 -> LLM (Groq) -> answer + sources
```

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # add your Groq API key and a model name from Groq's model list
```

## Usage

```bash
python -m citely.scrape
python -m citely.index
python -m citely.ask "How do I declare a query parameter?"
```

## Tests

```bash
python -m pytest
```

## Design choices

- **Heading-based chunks** keep each section's idea together and give a precise link.
- **Local embeddings** (Chroma's default model) cost nothing.
- **Grounded prompt** tells the model to say when the sources do not contain the answer.

## Limitations

- Command line only.
- Retrieval quality has not been formally evaluated.
- Very long code blocks may be cut off by the embedding model's input limit.
- Re-indexing does not remove sections deleted from the docs.
