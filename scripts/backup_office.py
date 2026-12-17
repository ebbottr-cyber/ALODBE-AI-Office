"""Consistent SQLite snapshot, including committed WAL contents."""
import sqlite3
from contextlib import closing
from datetime import datetime,timezone
from uuid import uuid4
from office.core import ROOT

def backup():
    source=ROOT/"var"/"office.sqlite3"
    if not source.is_file():
        raise FileNotFoundError(source)
    folder=ROOT/"var"/"backups"
    folder.mkdir(parents=True,exist_ok=True)
    target=folder/(datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")+"-"+uuid4().hex+".sqlite3")
    temp=target.with_suffix(".tmp")
    try:
        with closing(sqlite3.connect(source.resolve().as_uri()+"?mode=ro",uri=True)) as src,closing(sqlite3.connect(temp)) as dst:
            src.backup(dst)
            if dst.execute("PRAGMA integrity_check").fetchall()!=[("ok",)]:
                raise RuntimeError("BACKUP_INTEGRITY_FAILED")
        temp.replace(target)
        return target
    finally:
        temp.unlink(missing_ok=True)

if __name__=="__main__":
    print(backup())
