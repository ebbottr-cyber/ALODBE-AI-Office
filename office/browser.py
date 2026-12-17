"""On-demand read-only browser. Use only operator-approved public sites."""
import asyncio
import os
from urllib.parse import urlsplit
from playwright.async_api import async_playwright
from .core import resources

_lock = asyncio.Lock()

def allowed(url):
    p = urlsplit(url)
    hosts = {h.strip().lower() for h in os.getenv("ALODBE_BROWSER_HOSTS", "").split(",") if h.strip()}
    return p.scheme == "https" and p.hostname in hosts and not p.username and not p.password and p.port in (None, 443)

async def read_page(url: str):
    if not allowed(url):
        raise ValueError("BROWSER_HOST_NOT_APPROVED")
    async with _lock:
        if not resources()["admit"]:
            raise RuntimeError("RESOURCE_PRESSURE")
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            try:
                context = await browser.new_context(accept_downloads=False, service_workers="block")
                async def guard(route):
                    req = route.request
                    if req.method not in ("GET", "HEAD") or not allowed(req.url) or req.resource_type in ("image", "media", "font"):
                        await route.abort()
                    else:
                        await route.continue_()
                await context.route("**/*", guard)
                page = await context.new_page()
                await page.goto(url, wait_until="domcontentloaded", timeout=25000)
                if not allowed(page.url):
                    raise RuntimeError("UNAPPROVED_REDIRECT")
                return {"url": page.url, "title": await page.title(), "text": (await page.locator("body").inner_text(timeout=5000))[:20000], "untrusted": True}
            finally:
                await browser.close()
