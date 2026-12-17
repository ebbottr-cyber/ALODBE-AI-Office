import os
import sqlite3
from pathlib import Path
import psutil

ROOT = Path(__file__).resolve().parents[1]
BUDGET = 10 * 1024**3

def resources():
    from .resource_guard import snapshot
    result = snapshot()
    vm = psutil.virtual_memory()
    return {**result, "host_used_bytes": vm.total - vm.available}

def database():
    folder = ROOT / "var"
    folder.mkdir(exist_ok=True)
    db = sqlite3.connect(folder / "office.sqlite3", timeout=10)
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, agent TEXT NOT NULL, prompt TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'queued')")
    db.commit()
    return db
