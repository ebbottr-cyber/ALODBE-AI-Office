"""Persistent recurring text tasks, explicit worker tick, no external actions."""
import time
from contextlib import closing
from .core import database
from .organization import AGENTS
from .runner import run_task

def _init(db):
    db.execute("""CREATE TABLE IF NOT EXISTS schedules(
        id INTEGER PRIMARY KEY, agent TEXT NOT NULL, prompt TEXT NOT NULL,
        interval_s INTEGER NOT NULL, next_run INTEGER NOT NULL,
        enabled INTEGER NOT NULL DEFAULT 1)""")
    db.execute("""CREATE TABLE IF NOT EXISTS schedule_runs(
        id INTEGER PRIMARY KEY, schedule_id INTEGER NOT NULL,
        due_at INTEGER NOT NULL, status TEXT NOT NULL,
        result_id INTEGER, UNIQUE(schedule_id,due_at))""")

def create_schedule(agent,prompt,interval_s,first_run):
    if agent not in {a.id for a in AGENTS} or not isinstance(prompt,str) or not prompt.strip() or len(prompt)>8000:
        raise ValueError("INVALID_TASK")
    if type(interval_s) is not int or not 900<=interval_s<=31536000 or type(first_run) is not int or first_run<0:
        raise ValueError("INVALID_SCHEDULE")
    with closing(database()) as db, db:
        _init(db)
        return db.execute("INSERT INTO schedules(agent,prompt,interval_s,next_run) VALUES(?,?,?,?)",(agent,prompt,interval_s,first_run)).lastrowid

def disable(schedule_id):
    with closing(database()) as db, db:
        _init(db)
        return db.execute("UPDATE schedules SET enabled=0 WHERE id=?",(schedule_id,)).rowcount==1

def claim(now):
    with closing(database()) as db, db:
        _init(db)
        db.execute("BEGIN IMMEDIATE")
        row=db.execute("SELECT id,agent,prompt,interval_s,next_run FROM schedules WHERE enabled=1 AND next_run<=? ORDER BY next_run,id LIMIT 1",(now,)).fetchone()
        if not row:
            return None
        sid,agent,prompt,interval,due=row
        run_id=db.execute("INSERT INTO schedule_runs(schedule_id,due_at,status) VALUES(?,?,'running')",(sid,due)).lastrowid
        next_due=due+((now-due)//interval+1)*interval
        db.execute("UPDATE schedules SET next_run=? WHERE id=?",(next_due,sid))
        return run_id,agent,prompt

async def tick(model="qwen3:4b",now=None):
    from .core import resources
    if not resources()["admit"]:
        return {"status":"resource_pressure"}
    job=claim(int(time.time()) if now is None else now)
    if job is None:
        return {"status":"idle"}
    run_id,agent,prompt=job
    try:
        result=await run_task(agent,prompt,model)
    except BaseException:
        with closing(database()) as db, db:
            db.execute("UPDATE schedule_runs SET status='failed' WHERE id=?",(run_id,))
        raise
    with closing(database()) as db, db:
        db.execute("UPDATE schedule_runs SET status='review',result_id=? WHERE id=?",(result["id"],run_id))
    return {"status":"review","run_id":run_id,"result_id":result["id"]}
