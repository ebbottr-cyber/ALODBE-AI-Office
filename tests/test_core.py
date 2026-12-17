import unittest
from office.core import resources, BUDGET
from office.api import agents

class CoreTests(unittest.TestCase):
    def test_budget(self):
        self.assertEqual(resources()["budget_bytes"], 10 * 1024**3)
    def test_agents(self):
        self.assertEqual(len({a["id"] for a in agents()}), 8)
