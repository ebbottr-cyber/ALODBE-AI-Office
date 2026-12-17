"""SearXNG JSON search adapter. Results are untrusted external data."""
import os
from urllib.parse import urlsplit
import httpx

async def search(query: str, limit: int = 10):
    query = query.strip()
    if not query or len(query) > 500 or not 1 <= limit <= 20:
        raise ValueError("INVALID_SEARCH")
    endpoint = os.environ.get("ALODBE_SEARXNG_URL", "").rstrip("/")
    parsed = urlsplit(endpoint)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise RuntimeError("SEARCH_ENDPOINT_NOT_CONFIGURED")
    async with httpx.AsyncClient(timeout=15, follow_redirects=False) as client:
        response = await client.get(endpoint + "/search", params={"q": query, "format": "json", "language": "tr-TR"})
        response.raise_for_status()
        payload = response.json()
    results = []
    seen = set()
    for item in payload.get("results", []):
        url = item.get("url", "")
        if urlsplit(url).scheme not in {"http", "https"} or url in seen:
            continue
        seen.add(url)
        results.append({"title": str(item.get("title", ""))[:300], "url": url, "snippet": str(item.get("content", ""))[:1000], "untrusted": True})
        if len(results) >= limit:
            break
    return results
