import json
from .core import ROOT
from .organization import AGENTS

def available_skills(agent_id: str):
    if agent_id not in {a.id for a in AGENTS}:
        raise ValueError("UNKNOWN_AGENT")
    items = json.loads((ROOT / "config" / "skills.json").read_text(encoding="utf-8"))
    return [s for s in items if agent_id == "director" or agent_id in s["agents"]]

def executable_skills(agent_id: str):
    return [s for s in available_skills(agent_id) if s["status"] == "validated"]
