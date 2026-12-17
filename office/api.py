import json
from contextlib import closing
import httpx
from fastapi import FastAPI
from .core import ROOT, database, resources

app = FastAPI(title="ALODBE AI OFFICE", version="0.1.26")

@app.get("/health")
def health():
    with closing(database()) as db:
        db.execute("SELECT 1")
    return {"ok": True, "resources": resources(), "hermes_integrated": False}

@app.get("/agents")
def agents():
    return json.loads((ROOT / "config" / "agents.json").read_text(encoding="utf-8"))

@app.get("/models")
async def models():
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            response = await client.get("http://127.0.0.1:11434/api/tags")
            response.raise_for_status()
            return {"available": True, "models": response.json().get("models", [])}
    except (httpx.HTTPError, ValueError):
        return {"available": False, "models": []}
