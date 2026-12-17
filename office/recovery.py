"""Explicit recovery for a stopped, single-instance office."""
from contextlib import closing
from .core import database
from .project_worker import init
from .scheduler import _init as init_scheduler

def recover_interrupted():
    with closing(database()) as db,db:
        init(db)
        init_scheduler(db)
        db.execute("BEGIN IMMEDIATE")
        counts={}
        for table in ("tasks","project_tasks","schedule_runs"):
            counts[table]=db.execute(f"UPDATE {table} SET status='failed' WHERE status='running'").rowcount
        return counts
