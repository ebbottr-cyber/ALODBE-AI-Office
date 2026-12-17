"""Fail-closed tool policy and local API authentication primitives."""
import os
import secrets
import hashlib
import json
from contextlib import closing
from .core import database

READ_TOOLS = {
    "director": {"search","calculate","draft","read_memory"},
    "personal": {"search","draft","read_memory"},
    "researcher": {"search","draft"},
    "business": {"search","calculate","draft"},
    "analyst": {"search","calculate","draft"},
    "creative": {"search","draft"},
    "developer": {"draft"},
    "operations": {"resource_status","draft"},
}
APPROVAL_ONLY = {"send_message","purchase","delete_file","change_system","publish"}

def authenticate(token):
    expected=os.environ.get("ALODBE_API_TOKEN","")
    return bool(len(expected)>=32 and isinstance(token,str) and secrets.compare_digest(expected.encode(),token.encode()))

def decision(agent,action):
    if agent not in READ_TOOLS:
        return "denied"
    if action in READ_TOOLS[agent]:
        return "allowed"
    if action in APPROVAL_ONLY:
        return "approval_required"
    return "denied"

def _init(db):
    db.execute("""CREATE TABLE IF NOT EXISTS approvals(
        id TEXT PRIMARY KEY, agent TEXT NOT NULL, action TEXT NOT NULL,
        payload_hash TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'pending',
        created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")

def request_approval(agent,action,payload):
    if decision(agent,action)!="approval_required":
        raise ValueError("ACTION_NOT_APPROVABLE")
    encoded=json.dumps(payload,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
    if len(encoded)>16000:
        raise ValueError("PAYLOAD_LIMIT")
    aid=secrets.token_hex(16)
    with closing(database()) as db, db:
        _init(db)
        db.execute("INSERT INTO approvals(id,agent,action,payload_hash) VALUES(?,?,?,?)",(aid,agent,action,hashlib.sha256(encoded).hexdigest()))
    return aid

def review_approval(aid,approved,token):
    if not authenticate(token):
        raise PermissionError("UNAUTHORIZED")
    if type(approved) is not bool:
        raise ValueError("INVALID_DECISION")
    with closing(database()) as db, db:
        _init(db)
        return db.execute("UPDATE approvals SET status=? WHERE id=? AND status='pending'",("approved" if approved else "rejected",aid)).rowcount==1
