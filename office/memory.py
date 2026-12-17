"""Explicitly saved, scoped local memory. No automatic extraction."""
from contextlib import closing
from .core import database

def _init(db):
    db.execute("""CREATE TABLE IF NOT EXISTS office_memory (
        scope TEXT NOT NULL, key TEXT NOT NULL, value TEXT NOT NULL,
        updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        PRIMARY KEY(scope,key))""")

def _validate(scope,key):
    if not isinstance(scope,str) or not scope.strip() or len(scope)>100:
        raise ValueError("INVALID_SCOPE")
    if not isinstance(key,str) or not key.strip() or len(key)>150:
        raise ValueError("INVALID_KEY")

def save(scope,key,value):
    _validate(scope,key)
    if not isinstance(value,str) or not value.strip() or len(value)>4000:
        raise ValueError("INVALID_VALUE")
    with closing(database()) as db, db:
        _init(db)
        db.execute("""INSERT INTO office_memory(scope,key,value) VALUES(?,?,?)
            ON CONFLICT(scope,key) DO UPDATE SET value=excluded.value,updated_at=CURRENT_TIMESTAMP""",(scope,key,value))

def recall(scope,query="",limit=10):
    _validate(scope,"query")
    if not isinstance(query,str) or len(query)>200 or not isinstance(limit,int) or not 1<=limit<=30:
        raise ValueError("INVALID_QUERY")
    with closing(database()) as db, db:
        _init(db)
        rows=db.execute("""SELECT key,value,updated_at FROM office_memory
            WHERE scope=? AND (instr(lower(key),lower(?))>0 OR instr(lower(value),lower(?))>0)
            ORDER BY updated_at DESC,key LIMIT ?""",(scope,query,query,limit)).fetchall()
        return [{"key":r[0],"value":r[1],"updated_at":r[2]} for r in rows]

def forget(scope,key):
    _validate(scope,key)
    with closing(database()) as db, db:
        _init(db)
        return db.execute("DELETE FROM office_memory WHERE scope=? AND key=?",(scope,key)).rowcount==1
