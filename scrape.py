import requests
import json
from bs4 import BeautifulSoup

def main():
    resp = requests.get("https://fastapi.tiangolo.com/sitemap.xml")
    soup = BeautifulSoup(resp.text, "html.parser")

    all_urls = [loc.text for loc in soup.find_all("loc")]
    tutorial_urls = [u for u in all_urls if "/tutorial/" in u or "/advanced/" in u]
    content = []
    print(len(tutorial_urls))
    for u in sorted(tutorial_urls):
        r = requests.get(u)
        soup = BeautifulSoup(r.text, "html.parser")
        sections = extract_sections(soup)
        for s in sections:
            text = extract_content_text(s['content_elements'])
            content.append({"heading":s["heading"]
            ,"text":text
            , "source_url":u})
    
    with open("tutorial_chunks.json", "w") as f:
        json.dump(content, f, indent=2)

def extract_sections(soup, heading_tags=("h1", "h2", "h3")):
    sections = []
    headers = soup.find_all(heading_tags)
    
    for header in headers:
        content_parts = []
        for sibling in header.find_next_siblings():
            # stop when we hit the next heading
            if sibling.name in heading_tags:
                break
            content_parts.append(sibling)
        
        sections.append({
            "heading": header.get_text(strip=True),
            "content_elements": content_parts,  # raw tags, not yet text
        })
    
    return sections

def extract_content_text(elements):
    parts = []
    for el in elements:
        if el.name == "pre":
            code = el.get_text()
            parts.append(f"\n```\n{code}\n```\n")
        else:
            parts.append(el.get_text())  # ← this line is essential — must call .get_text()
    return "\n".join(parts)

if __name__ == "__main__":
    main()

