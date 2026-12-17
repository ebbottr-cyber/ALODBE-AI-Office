"""Explicit operator-selected page reading; disabled until network isolation is verified."""
import os
from .resource_guard import require_capacity

async def read_selected(url):
    if os.environ.get("ALODBE_PAGE_READING_ENABLED")!="1":
        raise RuntimeError("PAGE_READING_DISABLED")
    require_capacity()
    from .browser import read_page
    result=await read_page(url)
    return {"url":result["url"],"title":result["title"],"excerpt":result["text"][:6000],"untrusted":True,"verification":"PAGE_EXCERPT_ONLY"}
