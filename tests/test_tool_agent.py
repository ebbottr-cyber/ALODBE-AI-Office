import unittest
from office.tool_agent import parse_call
class ToolAgentTests(unittest.TestCase):
    def test_search(self):
        self.assertEqual(parse_call('{"action":"search","args":{"query":"test"}}',"researcher")["action"],"search")
    def test_denied(self):
        for action in ("purchase","read_memory","resource_status"):
            with self.assertRaises(ValueError):
                parse_call('{"action":"'+action+'","args":{}}',"researcher")
