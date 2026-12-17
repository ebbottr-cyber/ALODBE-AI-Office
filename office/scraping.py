"""Parse bounded HTML obtained through an approved fetch layer; no network access."""
from scrapling import Selector

MAX_HTML_BYTES = 2_000_000

def extract_html(html: str) -> dict:
    if not isinstance(html, str) or len(html.encode("utf-8")) > MAX_HTML_BYTES:
        raise ValueError("INVALID_HTML_SIZE")
    page = Selector(html)
    title = page.css("title::text").get() or ""
    headings = page.css("h1::text, h2::text").getall()
    paragraphs = page.css("p::text").getall()
    return {"title": str(title)[:300],
            "headings": [str(h)[:500] for h in headings[:50]],
            "text": "\n".join(str(p) for p in paragraphs)[:20000],
            "untrusted": True}
