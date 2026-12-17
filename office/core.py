import os
import sqlite3
from pathlib import Path
import psutil

ROOT = Path(__file__).resolve().parents[1]
BUDGET = 10 * 1024**3

def resources():
    vm = psutil.virtual_memory()
    # Conservative host-wide pressure check; not a hard process-group cap.
    used = vm.total - vm.available
    return {"host_used_bytes": used, "host_available_bytes": vm.available,
            "budget_bytes": BUDGET, "admit": vm.available >= 2 * 1024**3 and vm.percent < 85}

def database():
    folder = ROOT / "var"
    folder.mkdir(exist_ok=True)
    db = sqlite3.connect(folder / "office.sqlite3", timeout=10)
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, agent TEXT NOT NULL, prompt TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'queued')")
    db.commit()
    return db
