"""Atomic project task claim and durable result linkage."""
import asyncio
from contextlib import closing
from .core import database
from .projects import _init
from .runner import run_task
from .resource_guard import require_capacity
from .model_policy import default_model

_lock=asyncio.Lock()

def init(db):
    _init(db)
    db.execute("CREATE TABLE IF NOT EXISTS project_results(project_task_id INTEGER PRIMARY KEY,runner_task_id INTEGER NOT NULL)")

def claim():
    with closing(database()) as db, db:
        init(db)
        db.execute("BEGIN IMMEDIATE")
        row=db.execute("SELECT id,agent,prompt FROM project_tasks WHERE status='queued' ORDER BY id LIMIT 1").fetchone()
        if row:
            db.execute("UPDATE project_tasks SET status='running' WHERE id=?",(row[0],))
        return row

async def tick_project():
    async with _lock:
        require_capacity()
        model=default_model()
        job=claim()
        if not job:
            return {"status":"idle"}
        tid,agent,prompt=job
        try:
            result=await run_task(agent,prompt,model)
            with closing(database()) as db,db:
                init(db)
                db.execute("INSERT INTO project_results VALUES(?,?)",(tid,result["id"]))
                db.execute("UPDATE project_tasks SET status='review' WHERE id=?",(tid,))
            return {"status":"review","project_task_id":tid,"runner_task_id":result["id"]}
        except BaseException:
            with closing(database()) as db,db:
                db.execute("UPDATE project_tasks SET status='failed' WHERE id=? AND status='running'",(tid,))
            raise

def interrupted():
    with closing(database()) as db,db:
        init(db)
        return [r[0] for r in db.execute("SELECT id FROM project_tasks WHERE status='running' ORDER BY id")]
