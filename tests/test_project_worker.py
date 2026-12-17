import unittest
import sqlite3
from contextlib import closing
import tempfile
from pathlib import Path
from unittest.mock import patch
from office.project_worker import claim,init

class WorkerTests(unittest.TestCase):
    def test_claim_once(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"test.sqlite3"
            def connect(): return sqlite3.connect(path)
            with closing(connect()) as db, db:
                init(db)
                db.execute("INSERT INTO projects(name,goal) VALUES('test','goal')")
                db.execute("INSERT INTO project_tasks(project_id,agent,prompt) VALUES(1,'personal','test')")
            with patch("office.project_worker.database",side_effect=connect):
                self.assertEqual(claim()[0],1)
                self.assertIsNone(claim())
