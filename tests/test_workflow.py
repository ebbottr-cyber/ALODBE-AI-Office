import unittest
from office.workflow import Evidence, STAGES, next_stage, release_allowed

class WorkflowTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(next_stage([]), "plan")
    def test_skip(self):
        with self.assertRaises(ValueError):
            next_stage([Evidence("test", "log", True)])
    def test_failure(self):
        self.assertEqual(next_stage([Evidence("plan", "plan.md", False)]), "plan")
    def test_approval(self):
        items = [Evidence(s, "artifact:"+s, True) for s in STAGES]
        self.assertFalse(release_allowed(items, False))
        self.assertTrue(release_allowed(items, True))
