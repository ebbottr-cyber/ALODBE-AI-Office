import unittest
from office.organization import AGENTS, route
from office.task_policy import validate_transition, requires_approval

class OrganizationTests(unittest.TestCase):
    def test_hierarchy(self):
        self.assertEqual(len({a.id for a in AGENTS}), 8)
        self.assertEqual(sum(a.manager is None for a in AGENTS), 1)
        self.assertTrue(all(a.manager == "director" for a in AGENTS[1:]))
    def test_routing(self):
        self.assertEqual(route("commerce").id, "business")
        self.assertEqual(route("unknown").id, "director")
    def test_lifecycle(self):
        self.assertEqual(validate_transition("running", "review"), "review")
        with self.assertRaises(ValueError):
            validate_transition("queued", "completed")
    def test_approval(self):
        self.assertTrue(requires_approval("publish"))
        self.assertTrue(requires_approval("unknown"))
        self.assertFalse(requires_approval("draft"))
