"""Fail closed until an isolated Hermes runtime is validated."""
from shutil import which

def status():
    return {"installed_on_path": which("hermes") is not None,
            "enabled": False,
            "reason": "ISOLATION_MODEL_AND_RESOURCE_VALIDATION_REQUIRED"}
