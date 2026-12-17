import unittest
from unittest.mock import patch,AsyncMock
from office.tool_dispatch import dispatch

class DispatchTests(unittest.IsolatedAsyncioTestCase):
    async def test_denied(self):
        with self.assertRaises(PermissionError):
            await dispatch("researcher","purchase",{})
    async def test_search(self):
        with patch("office.tool_dispatch.require_capacity"),patch("office.tool_dispatch.search",new_callable=AsyncMock,return_value=[]) as search:
            result=await dispatch("researcher","search",{"query":"test"})
            self.assertTrue(result["untrusted"])
            search.assert_awaited_once_with("test",limit=5)
