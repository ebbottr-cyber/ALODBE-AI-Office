import unittest
from unittest.mock import patch
from office.hermes_gate import status

class HermesGateTests(unittest.TestCase):
    def test_installed_is_not_authorized(self):
        with patch('office.hermes_gate.which', return_value='hermes.exe'):
            self.assertTrue(status()['installed_on_path'])
            self.assertFalse(status()['enabled'])
