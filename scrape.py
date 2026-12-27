"""Scrape the FastAPI tutorial and advanced guides into structured JSON."""
import json
import re
import time
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup

SITEMAP = "https://fastapi.tiangolo.com/sitemap.xml"
OUTPUT = "tutorial_chunks.json"
HEADINGS = ("h1", "h2", "h3")
ENGLISH_DOCS = re.compile(r"^/(tutorial|advanced)/")


def fetch(session, url):
    response = session.get(url, timeout=30)
    response.raise_for_status()
    response.encoding = "utf-8"
    return response.text


def select_urls(sitemap_xml):
    """Keep English tutorial and advanced pages only."""
    soup = BeautifulSoup(sitemap_xml, "html.parser")
    urls = (loc.get_text(strip=True) for loc in soup.find_all("loc"))
    return sorted(u for u in urls if ENGLISH_DOCS.match(urlparse(u).path))


def extract_sections(soup):
    """Return each heading with the elements that follow it."""
    sections = []
    for header in soup.find_all(HEADINGS):
        elements = []
        for sibling in header.find_next_siblings():
            if sibling.name in HEADINGS:
                break
            elements.append(sibling)
        heading = header.get_text(strip=True).rstrip("¶")
        sections.append({"heading": heading, "elements": elements})
    return sections


def extract_text(elements):
    """Join element text, fencing code blocks."""
    parts = []
    for element in elements:
        text = element.get_text()
        parts.append(f"\n```\n{text}\n```\n" if element.name == "pre" else text)
    return "\n".join(parts)


def main():
    chunks = []
    with requests.Session() as session:
        urls = select_urls(fetch(session, SITEMAP))
        print(f"Found {len(urls)} pages")
        for url in urls:
            try:
                soup = BeautifulSoup(fetch(session, url), "html.parser")
            except requests.RequestException as error:
                print(f"Skipped {url}: {error}")
                continue
            for section in extract_sections(soup):
                chunks.append({
                    "heading": section["heading"],
                    "text": extract_text(section["elements"]),
                    "source_url": url,
                })
            time.sleep(0.5)

    with open(OUTPUT, "w", encoding="utf-8") as file:
        json.dump(chunks, file, indent=2, ensure_ascii=False)
    print(f"Saved {len(chunks)} sections to {OUTPUT}")


if __name__ == "__main__":
    main()
