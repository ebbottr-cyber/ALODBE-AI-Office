"""Explicit local model profiles; no automatic downloads or fallback."""
import os

PROFILES={
    "qwen2.5:7b":{"num_ctx":4096,"num_predict":512},
    "qwen3:4b":{"num_ctx":4096,"num_predict":1024},
    "qwen3:8b":{"num_ctx":4096,"num_predict":1024},
}

def settings(model):
    if model not in PROFILES:
        raise ValueError("MODEL_NOT_APPROVED")
    threads=int(os.environ.get("ALODBE_MODEL_THREADS","6"))
    if not 1<=threads<=12:
        raise ValueError("INVALID_THREAD_COUNT")
    return {**PROFILES[model],"num_thread":threads}

def default_model():
    model=os.environ.get("ALODBE_MODEL","qwen3:4b")
    settings(model)
    return model
