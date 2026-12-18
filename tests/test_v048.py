import unittest
from office.calculator import calculate
from office.model_policy import settings
from office.tool_dispatch import dispatch
from office.organization import AGENTS,route
from office.role_profiles import system_prompt
class RecoveryTests(unittest.IsolatedAsyncioTestCase):
    def test_model(self):
        self.assertEqual(settings('qwen2.5:7b')['num_ctx'],4096)
    def test_decimal(self):
        self.assertEqual(calculate({'op':'subtract','a':'120','b':'75'})['result'],'45')
        self.assertEqual(calculate({'op':'percent','a':'500','b':'15'})['result'],'75')
        for b in ('NaN','Infinity','1e100',0):
            with self.assertRaises(ValueError): calculate({'op':'divide','a':1,'b':b})
    async def test_permission(self):
        self.assertEqual(await dispatch('analyst','calculate',{'op':'add','a':1,'b':2}),{'result':'3'})
        with self.assertRaises(PermissionError): await dispatch('researcher','calculate',{})
    def test_agents(self):
        self.assertEqual(len({a.id for a in AGENTS}),8)
        for a in AGENTS:
            self.assertTrue(system_prompt(a.id))
            for c in a.capabilities: self.assertEqual(route(c),a)
