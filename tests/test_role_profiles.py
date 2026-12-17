import unittest
from office.organization import AGENTS
from office.role_profiles import system_prompt

class ProfileTests(unittest.TestCase):
    def test_all_agents(self):
        prompts = [system_prompt(a.id) for a in AGENTS]
        self.assertEqual(len(set(prompts)), 8)
        self.assertTrue(all("Türkçe" in p for p in prompts))
    def test_unknown(self):
        with self.assertRaises(ValueError):
            system_prompt("unknown")
