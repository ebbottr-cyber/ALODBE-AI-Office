"""Explicit bounded tool requests; no arbitrary code execution."""
from .security import decision
from .resource_guard import require_capacity,snapshot
from .search import search
from .memory import recall
from .calculator import calculate

async def dispatch(agent,action,args):
    if decision(agent,action)!="allowed":
        raise PermissionError("TOOL_NOT_ALLOWED")
    if not isinstance(args,dict):
        raise ValueError("INVALID_ARGS")
    if action=="calculate":
        return calculate(args)
    require_capacity()
    if action=="search" and set(args)=={"query"} and isinstance(args["query"],str):
        return {"untrusted":True,"results":await search(args["query"],limit=5)}
    if action=="resource_status" and not args:
        return snapshot()
    if action=="read_memory" and set(args)=={"query"} and isinstance(args["query"],str):
        return {"untrusted":True,"records":recall("personal",args["query"],limit=5)}
    raise ValueError("TOOL_NOT_IMPLEMENTED_OR_INVALID_ARGS")
