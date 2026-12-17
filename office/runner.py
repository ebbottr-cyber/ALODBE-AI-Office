"""Single local inference task with durable outcome storage."""
import asyncio
from contextlib import closing
from .core import database, resources
from .model_gateway import gateway
from .role_profiles import system_prompt

_lock = asyncio.Lock()

async def run_task(agent_id: str, prompt: str, model: str = "qwen3:4b"):
    profile = system_prompt(agent_id)
    if not prompt.strip() or len(prompt) > 8000:
        raise ValueError("INVALID_PROMPT")
    async with _lock:
        if not resources()["admit"]:
            raise RuntimeError("RESOURCE_PRESSURE")
        with closing(database()) as db:
            db.execute("CREATE TABLE IF NOT EXISTS task_results (task_id INTEGER PRIMARY KEY, output TEXT NOT NULL)")
            cur = db.execute("INSERT INTO tasks(agent,prompt,status) VALUES(?,?,?)", (agent_id,prompt,"running"))
            task_id = cur.lastrowid
            db.commit()
        try:
            output = await gateway.chat(model, [{"role":"system","content":profile},{"role":"user","content":prompt}])
            with closing(database()) as db:
                with db:
                    db.execute("INSERT INTO task_results(task_id,output) VALUES(?,?)",(task_id,output))
                    db.execute("UPDATE tasks SET status='review' WHERE id=?",(task_id,))
            return {"id":task_id,"agent":agent_id,"status":"review","output":output}
        except BaseException:
            with closing(database()) as db:
                with db:
                    db.execute("UPDATE tasks SET status='failed' WHERE id=?",(task_id,))
            raise
