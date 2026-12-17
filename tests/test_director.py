import unittest
from unittest.mock import AsyncMock, patch
from office.director import parse_plan, coordinate

class DirectorTests(unittest.IsolatedAsyncioTestCase):
    def test_invalid(self):
        for value in ['[]','[{"agent":"director","task":"x"}]','[{"agent":"personal","task":""}]']:
            with self.assertRaises(ValueError):
                parse_plan(value)
    async def test_sequence(self):
        outputs=[{"id":1,"output":'[{"agent":"business","task":"analiz"}]'},{"id":2,"agent":"business","output":"taslak"},{"id":3,"output":"sonuc"}]
        with patch("office.director.run_task",new_callable=AsyncMock,side_effect=outputs) as runner:
            result=await coordinate("urun")
            self.assertEqual(result["status"],"review")
            self.assertEqual([c.args[0] for c in runner.call_args_list],["director","business","director"])
