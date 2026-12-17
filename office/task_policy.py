"""Explicit task lifecycle; execution and persistence are separate concerns."""
TRANSITIONS = {
    "queued": {"running", "cancelled"},
    "running": {"review", "failed", "awaiting_approval", "cancelled"},
    "awaiting_approval": {"queued", "cancelled"},
    "review": {"completed", "queued", "failed"},
    "failed": {"queued"},
    "completed": set(),
    "cancelled": set(),
}

def validate_transition(current: str, target: str):
    if target not in TRANSITIONS.get(current, set()):
        raise ValueError("INVALID_TASK_TRANSITION")
    return target

def requires_approval(action: str) -> bool:
    return action not in {"read", "calculate", "draft", "search"}
