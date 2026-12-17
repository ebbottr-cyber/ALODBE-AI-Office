"""Authenticated local chat API; explicit agent selection."""
from contextlib import closing
from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel, Field
from .core import database
from .security import authenticate
from .runner import run_task
from .director import coordinate
from .organization import AGENTS
from .resource_guard import require_capacity

router=APIRouter(prefix="/api/chat")
class Message(BaseModel):
    agent: str = "director"
    prompt: str = Field(min_length=1,max_length=3000)
    team: bool = False

def check(auth):
    if not auth or not auth.startswith("Bearer ") or not authenticate(auth[7:]):
        raise HTTPException(401,"UNAUTHORIZED")

@router.post("")
async def chat(message:Message, authorization:str|None=Header(default=None)):
    check(authorization)
    if message.agent not in {a.id for a in AGENTS} or not message.prompt.strip():
        raise HTTPException(400,"INVALID_MESSAGE")
    if message.team and message.agent!="director":
        raise HTTPException(400,"TEAM_REQUIRES_DIRECTOR")
    try:
        require_capacity()
        if message.team:
            return await coordinate(message.prompt)
        return await run_task(message.agent,message.prompt)
    except RuntimeError:
        raise HTTPException(503,"TASK_UNAVAILABLE")
    except ValueError:
        raise HTTPException(400,"INVALID_TASK")

@router.get("/history")
def history(authorization:str|None=Header(default=None)):
    check(authorization)
    with closing(database()) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS task_results(task_id INTEGER PRIMARY KEY,output TEXT NOT NULL)")
        rows=db.execute("SELECT t.id,t.agent,t.prompt,t.status,r.output FROM tasks t LEFT JOIN task_results r ON t.id=r.task_id ORDER BY t.id DESC LIMIT 50").fetchall()
        return [dict(zip(("id","agent","prompt","status","output"),row)) for row in rows]
