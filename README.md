# FastAPI Docs Scraper

A Python scraper that turns the FastAPI **Tutorial** and **Advanced** guides into structured JSON, ready for search or RAG pipelines.

## How it works

```
sitemap.xml -> filter English pages -> split by heading -> extract text and code -> JSON
```

## Features

- Discovers pages through the site's sitemap
- Splits each page into sections by `h1`, `h2` and `h3` headings
- Wraps code blocks in code fences
- Records the source URL of every section
- Uses request timeouts, skips pages that fail and pauses between requests

## Requirements

- Python 3.10 or newer

## Installation

```bash
git clone https://github.com/Mo7amed01/web_scrapper.git
cd web_scrapper
pip install -r requirements.txt
```

## Usage

```bash
python scrape.py
```

The results are saved to `tutorial_chunks.json`.

## Output format

```json
[
  {
    "heading": "Section title",
    "text": "Section text and code",
    "source_url": "https://fastapi.tiangolo.com/tutorial/..."
  }
]
```

## Tests

```bash
pip install pytest
python -m pytest
```

## Limitations

- Built for the FastAPI docs' current page structure
- Sections are not limited in length, so long ones may need further splitting before embedding
- Links point to the page, not to the exact heading

## License

MIT. See [LICENSE](LICENSE). The scraped documentation belongs to the FastAPI project and is covered by its own license.
