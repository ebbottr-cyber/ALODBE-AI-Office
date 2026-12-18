"""Opt-in compatibility probe, not an agent execution interface."""
import asyncio
import os
import shutil
from .resource_guard import require_capacity

async def probe():
    if os.environ.get("ALODBE_HERMES_PROBE")!="1":
        return {"status":"disabled","execution_enabled":False}
    require_capacity()
    executable=os.environ.get("ALODBE_HERMES_EXE") or shutil.which("hermes")
    if not executable:
        return {"status":"not_installed","execution_enabled":False}
    if os.name=="nt" and not executable.lower().endswith(".exe"):
        return {"status":"native_executable_required","execution_enabled":False}
    env=os.environ.copy()
    if env.get("ALODBE_HERMES_HOME"):
        env["HERMES_HOME"]=env["ALODBE_HERMES_HOME"]
    for key in ("PYTHONPATH","PYTHONHOME","VIRTUAL_ENV","UV_PROJECT_ENVIRONMENT"):
        env.pop(key,None)
    process=await asyncio.create_subprocess_exec(executable,"--version",stdout=asyncio.subprocess.PIPE,stderr=asyncio.subprocess.PIPE,env=env)
    try:
        out,err=await asyncio.wait_for(process.communicate(),timeout=15)
    except (asyncio.TimeoutError,asyncio.CancelledError):
        if process.returncode is None:
            process.kill()
        await process.wait()
        raise
    return {"status":"probe_ok" if process.returncode==0 else "probe_failed","version":out.decode(errors="replace")[:500],"execution_enabled":False}
