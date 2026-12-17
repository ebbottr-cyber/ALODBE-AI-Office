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
            async with httpx.AsyncClient(timeout=180) as client:
                response = await client.post(
                    "http://127.0.0.1:11434/api/chat",
                    json={"model": model, "messages": messages, "stream": False,
                          "keep_alive": 0, "options": options})
                response.raise_for_status()
                return response.json()["message"]["content"]

gateway = OllamaGateway()
