import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from office.projects import create_project,list_projects,assign,tasks,transition

class ProjectTests(unittest.TestCase):
    def test_isolation_and_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("office.projects.database",side_effect=lambda:sqlite3.connect(Path(tmp)/"projects.db")):
                a=create_project("Commerce","Research products")
                b=create_project("Personal","Plan shopping")
                t=assign(a,"business","Compare products")
                self.assertEqual(len(list_projects()),2)
                self.assertEqual(tasks(b),[])
                self.assertEqual(tasks(a)[0]["status"],"queued")
                transition(t,"running")
                self.assertEqual(tasks(a)[0]["status"],"running")
                with self.assertRaises(ValueError):
                    transition(t,"completed")
                with self.assertRaises(ValueError):
                    assign(999,"business","Test")
