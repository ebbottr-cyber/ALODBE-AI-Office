import unittest
from importlib.util import find_spec
if find_spec("fastmcp") is None:
    raise unittest.SkipTest("Optional dependency: fastmcp")
from fastmcp import Client
from office.mcp_tools import mcp

class MCPTests(unittest.IsolatedAsyncioTestCase):
    async def test_read_only_registry(self):
        async with Client(mcp) as client:
            tools = await client.list_tools()
            self.assertEqual({t.name for t in tools}, {"list_agents", "list_skills", "resource_status"})
            result = await client.call_tool("list_agents", {})
            self.assertFalse(result.is_error)
