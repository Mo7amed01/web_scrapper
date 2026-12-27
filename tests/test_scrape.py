from bs4 import BeautifulSoup

from scrape import extract_sections, extract_text, select_urls


def test_only_english_docs_selected():
    xml = ("<urlset><url><loc>https://x.com/tutorial/a/</loc></url>"
           "<url><loc>https://x.com/de/tutorial/a/</loc></url></urlset>")
    assert select_urls(xml) == ["https://x.com/tutorial/a/"]


def test_sections_split_and_code_fenced():
    soup = BeautifulSoup("<h1>A¶</h1><pre>x = 1</pre><h2>B</h2><p>t</p>", "html.parser")
    first, second = extract_sections(soup)
    assert first["heading"] == "A" and second["heading"] == "B"
    assert "```\nx = 1\n```" in extract_text(first["elements"])
