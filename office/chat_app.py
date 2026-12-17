from .api import app
from .chat_api import router
app.include_router(router)

from .activity_api import router as activity_router
app.include_router(activity_router)

from .tools_api import router as tools_router
app.include_router(tools_router)

from .project_api import router as project_router
app.include_router(project_router)

import os
import asyncio
from contextlib import suppress
from .worker_loop import worker_loop

@app.on_event("startup")
async def start_worker():
    if os.environ.get("ALODBE_WORKER_ENABLED")=="1":
        app.state.office_worker=asyncio.create_task(worker_loop())

@app.on_event("shutdown")
async def stop_worker():
    worker=getattr(app.state,"office_worker",None)
    if worker:
        worker.cancel()
        with suppress(asyncio.CancelledError):
            await worker

from .research_api import router as research_router
app.include_router(research_router)
