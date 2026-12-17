from contextlib import closing
from fastapi import APIRouter,Header
from .chat_api import check
from .core import database
from .organization import AGENTS
router=APIRouter(prefix="/api/office")
@router.get("/activity")
def activity(authorization:str|None=Header(default=None)):
    check(authorization)
    with closing(database()) as db:
        rows=db.execute("SELECT agent,COUNT(*) FROM tasks WHERE status='running' GROUP BY agent").fetchall()
    counts=dict(rows)
    return [{"id":a.id,"title":a.title,"running":counts.get(a.id,0)} for a in AGENTS]
