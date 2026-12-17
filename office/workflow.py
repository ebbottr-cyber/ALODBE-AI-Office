from dataclasses import dataclass

STAGES = ("plan", "inspect", "implement", "test", "review", "verify")

@dataclass(frozen=True)
class Evidence:
    stage: str
    reference: str
    passed: bool

def next_stage(evidence: list[Evidence]) -> str:
    for i, item in enumerate(evidence):
        if i >= len(STAGES) or item.stage != STAGES[i] or not item.reference.strip():
            raise ValueError("INVALID_WORKFLOW_EVIDENCE")
        if not item.passed:
            if i != len(evidence)-1:
                raise ValueError("FAILED_STAGE_NOT_RESOLVED")
            return item.stage
    return STAGES[len(evidence)] if len(evidence) < len(STAGES) else "ready_for_approval"

def release_allowed(evidence: list[Evidence], approved: bool) -> bool:
    return next_stage(evidence) == "ready_for_approval" and approved
