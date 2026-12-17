import unittest
import os
import sqlite3
import tempfile
from pathlib import Path
from unittest.mock import patch
from office.security import authenticate,decision,request_approval,review_approval

class SecurityTests(unittest.TestCase):
    def test_policy(self):
        self.assertEqual(decision("researcher","search"),"allowed")
        self.assertEqual(decision("researcher","purchase"),"approval_required")
        self.assertEqual(decision("researcher","shell"),"denied")
        self.assertEqual(decision("unknown","search"),"denied")
    def test_approval(self):
        token="a"*40
        with tempfile.TemporaryDirectory() as tmp,patch.dict(os.environ,{"ALODBE_API_TOKEN":token}),patch("office.security.database",side_effect=lambda:sqlite3.connect(Path(tmp)/"test.db")):
            self.assertFalse(authenticate("wrong"))
            aid=request_approval("personal","purchase",{"item":"test"})
            with self.assertRaises(PermissionError):
                review_approval(aid,True,"wrong")
            self.assertTrue(review_approval(aid,False,token))
            self.assertFalse(review_approval(aid,True,token))
