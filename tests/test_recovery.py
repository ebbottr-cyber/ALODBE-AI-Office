import unittest
import sqlite3
import tempfile
from pathlib import Path
from contextlib import closing
from unittest.mock import patch
from office.recovery import recover_interrupted

class RecoveryTests(unittest.TestCase):
    def test_only_running(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"test.sqlite3"
            def connect(): return sqlite3.connect(path)
            with closing(connect()) as db,db:
                db.execute("CREATE TABLE tasks(id INTEGER PRIMARY KEY,status TEXT)")
                db.executemany("INSERT INTO tasks(status) VALUES(?)",[("running",),("queued",),("review",)])
            with patch("office.recovery.database",side_effect=connect):
                self.assertEqual(recover_interrupted()["tasks"],1)
                self.assertEqual(recover_interrupted()["tasks"],0)
            with closing(connect()) as db:
                self.assertEqual([r[0] for r in db.execute("SELECT status FROM tasks ORDER BY id")],["failed","queued","review"])
