import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from office.memory import save,recall,forget

class MemoryTests(unittest.TestCase):
    def test_persistence_and_scope(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("office.memory.database",side_effect=lambda:sqlite3.connect(Path(tmp)/"memory.db")):
                save("personal","language","Turkish")
                save("project-a","language","English")
                self.assertEqual(recall("personal")[0]["value"],"Turkish")
                save("personal","language","Turkish only")
                self.assertEqual(len(recall("personal","only")),1)
                self.assertTrue(forget("personal","language"))
                self.assertEqual(recall("personal"),[])
                self.assertEqual(len(recall("project-a")),1)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            save("","key","value")
