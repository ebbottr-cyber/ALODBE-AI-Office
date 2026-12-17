"""Persistent project and task assignments."""
from contextlib import closing
from .core import database
from .organization import AGENTS
from .task_policy import validate_transition

def _init(db):
    db.execute("PRAGMA foreign_keys=ON")
    db.execute("CREATE TABLE IF NOT EXISTS projects(id INTEGER PRIMARY KEY, name TEXT NOT NULL, goal TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
    db.execute("CREATE TABLE IF NOT EXISTS project_tasks(id INTEGER PRIMARY KEY, project_id INTEGER NOT NULL REFERENCES projects(id), agent TEXT NOT NULL, prompt TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'queued')")

def _text(value,limit):
    if not isinstance(value,str) or not value.strip() or len(value)>limit:
        raise ValueError("INVALID_TEXT")
    return value.strip()

def create_project(name,goal):
    name,goal=_text(name,150),_text(goal,4000)
    with closing(database()) as db, db:
        _init(db)
        return db.execute("INSERT INTO projects(name,goal) VALUES(?,?)",(name,goal)).lastrowid

def list_projects(limit=100):
    if not isinstance(limit,int) or not 1<=limit<=100:
        raise ValueError("INVALID_LIMIT")
    with closing(database()) as db, db:
        _init(db)
        return [dict(zip(("id","name","goal","created_at"),r)) for r in db.execute("SELECT id,name,goal,created_at FROM projects ORDER BY id DESC LIMIT ?",(limit,))]

def assign(project_id,agent,prompt):
    prompt=_text(prompt,8000)
    if agent not in {a.id for a in AGENTS}:
        raise ValueError("UNKNOWN_AGENT")
    with closing(database()) as db, db:
        _init(db)
        if not db.execute("SELECT 1 FROM projects WHERE id=?",(project_id,)).fetchone():
            raise ValueError("UNKNOWN_PROJECT")
        return db.execute("INSERT INTO project_tasks(project_id,agent,prompt) VALUES(?,?,?)",(project_id,agent,prompt)).lastrowid

def tasks(project_id,limit=100):
    if not isinstance(limit,int) or not 1<=limit<=100:
        raise ValueError("INVALID_LIMIT")
    with closing(database()) as db, db:
        _init(db)
        return [dict(zip(("id","agent","prompt","status"),r)) for r in db.execute("SELECT id,agent,prompt,status FROM project_tasks WHERE project_id=? ORDER BY id DESC LIMIT ?",(project_id,limit))]

def transition(task_id,new_status):
    with closing(database()) as db, db:
        _init(db)
        db.execute("BEGIN IMMEDIATE")
        row=db.execute("SELECT status FROM project_tasks WHERE id=?",(task_id,)).fetchone()
        if not row:
            raise ValueError("UNKNOWN_TASK")
        validate_transition(row[0],new_status)
        db.execute("UPDATE project_tasks SET status=? WHERE id=?",(new_status,task_id))
