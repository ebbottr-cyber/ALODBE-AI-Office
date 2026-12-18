"""Local Ollama adapter; no cloud fallback or automatic model downloads."""
import asyncio
import httpx
from .core import resources
from .model_policy import settings

class OllamaGateway:
    def __init__(self):
        self._lock = asyncio.Lock()

    async def chat(self, model: str, messages: list[dict], num_ctx: int = 4096):
        if not model.strip() or not 1024 <= num_ctx <= 8192:
            raise ValueError("INVALID_MODEL_CONFIGURATION")
        options = settings(model)
        options["num_ctx"] = min(num_ctx, options["num_ctx"])
        async with self._lock:
            if not resources()["admit"]:
                raise RuntimeError("RESOURCE_PRESSURE")
            if model == "qwen2.5:7b":
                state = resources()
                if state["host_available_bytes"] < 9*1024**3 or state["estimated_rss_bytes"]+7*1024**3 >= state["threshold_bytes"]:
                    raise RuntimeError("MODEL_RESOURCE_PRESSURE")
            async with httpx.AsyncClient(timeout=180, trust_env=False) as client:
                loaded = await client.get("http://127.0.0.1:11434/api/ps")
                loaded.raise_for_status()
                if loaded.json()["models"]:
                    raise RuntimeError("MODEL_ALREADY_LOADED")
                response = await client.post(
                    "http://127.0.0.1:11434/api/chat",
                    json={"model": model, "messages": messages, "stream": False,
                          "keep_alive": 0, "options": options})
                response.raise_for_status()
                data=response.json()
                if data.get("done_reason") == "length":
                    raise RuntimeError("MODEL_OUTPUT_TRUNCATED")
                return data["message"]["content"]

gateway = OllamaGateway()
