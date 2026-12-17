import unittest
import tempfile
import sqlite3
from pathlib import Path
from unittest.mock import patch, AsyncMock
from office.runner import run_task

class RunnerTests(unittest.IsolatedAsyncioTestCase):
    async def test_success(self):
        with tempfile.TemporaryDirectory() as tmp:
            def db():
                c=sqlite3.connect(Path(tmp)/"test.db")
                c.execute("CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY,agent TEXT,prompt TEXT,status TEXT)")
                return c
            with patch("office.runner.database",db), patch("office.runner.resources",return_value={"admit":True}), patch("office.runner.gateway.chat",new_callable=AsyncMock,return_value="Test"):
                result=await run_task("director","Merhaba")
                self.assertEqual(result["status"],"review")
                self.assertEqual(result["output"],"Test")
    async def test_invalid(self):
        with self.assertRaises(ValueError):
            await run_task("director","")
