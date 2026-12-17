import unittest
from office.skill_registry import available_skills, executable_skills

class SkillTests(unittest.TestCase):
    def test_scope(self):
        self.assertIn("spreadsheet", {s["id"] for s in available_skills("analyst")})
        self.assertNotIn("software_testing", {s["id"] for s in available_skills("personal")})
    def test_unvalidated_disabled(self):
        self.assertEqual(executable_skills("director"), [])
    def test_unknown(self):
        with self.assertRaises(ValueError):
            available_skills("unknown")
