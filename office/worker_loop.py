"""Opt-in background loop in the same process as the inference gateway."""
import asyncio
import logging
from .project_worker import tick_project
from .scheduler import tick
from .model_policy import default_model

async def worker_loop():
    while True:
        for action in (tick_project,lambda:tick(default_model())):
            try:
                await action()
            except Exception:
                logging.exception("Office worker task failed")
        await asyncio.sleep(30)
