import unittest
import sqlite3
import tempfile
from pathlib import Path
from unittest.mock import patch
from office.scheduler import create_schedule,claim,disable

class SchedulerTests(unittest.TestCase):
    def test_claim_and_skip_backlog(self):
        with tempfile.TemporaryDirectory() as tmp, patch("office.scheduler.database",side_effect=lambda:sqlite3.connect(Path(tmp)/"test.db")):
            sid=create_schedule("personal","Plan",900,1000)
            self.assertIsNone(claim(999))
            self.assertIsNotNone(claim(3000))
            self.assertIsNone(claim(3000))
            self.assertTrue(disable(sid))
            self.assertIsNone(claim(5000))
    def test_invalid_interval(self):
        with self.assertRaises(ValueError):
            create_schedule("personal","Plan",1,1000)
