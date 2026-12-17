"""Operator-only tools; no autonomous external actions."""
import re
import asyncio
from typing import Literal
from fastapi import APIRouter, Header, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from .chat_api import check
from .core import ROOT
from .artifacts import create
from .scheduler import create_schedule, disable, tick
from .model_policy import default_model
from .resource_guard import require_capacity

router=APIRouter(prefix="/api/tools")
_lock=asyncio.Lock()

class ArtifactRequest(BaseModel):
    kind: Literal["xlsx","docx","pptx","pdf"]
    title: str = Field(min_length=1,max_length=150)
    lines: list[str] = Field(min_length=1,max_length=100)

@router.post("/artifacts")
async def artifact(body:ArtifactRequest,authorization:str|None=Header(default=None)):
    check(authorization)
    async with _lock:
        try:
            require_capacity()
            result=await asyncio.to_thread(create,body.kind,body.title,body.lines)
        except ValueError:
            raise HTTPException(400,"INVALID_CONTENT")
        except (ImportError,RuntimeError):
            raise HTTPException(503,"ARTIFACT_UNAVAILABLE")
    return {**result,"download":"/api/tools/artifacts/"+result["filename"]}

@router.get("/artifacts/{filename}")
def download(filename:str,authorization:str|None=Header(default=None)):
    check(authorization)
    if not re.fullmatch(r"[0-9a-f]{32}\.(xlsx|docx|pptx|pdf)",filename):
        raise HTTPException(404,"NOT_FOUND")
    folder=(ROOT/"var"/"artifacts").resolve()
    path=(folder/filename).resolve()
    if path.parent!=folder or not path.is_file():
        raise HTTPException(404,"NOT_FOUND")
    return FileResponse(path,filename=filename,headers={"Cache-Control":"no-store"})

class ScheduleRequest(BaseModel):
    agent:str
    prompt:str=Field(min_length=1,max_length=8000)
    interval_s:int=Field(ge=900,le=31536000)
    first_run:int=Field(ge=0)

@router.post("/schedules")
def schedule(body:ScheduleRequest,authorization:str|None=Header(default=None)):
    check(authorization)
    try:
        return {"id":create_schedule(body.agent,body.prompt,body.interval_s,body.first_run)}
    except ValueError:
        raise HTTPException(400,"INVALID_SCHEDULE")

@router.delete("/schedules/{schedule_id}")
def stop(schedule_id:int,authorization:str|None=Header(default=None)):
    check(authorization)
    return {"disabled":disable(schedule_id)}

@router.post("/schedules/tick")
async def run_due(authorization:str|None=Header(default=None)):
    check(authorization)
    async with _lock:
        return await tick(default_model())
