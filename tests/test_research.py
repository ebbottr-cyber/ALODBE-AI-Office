import unittest
from unittest.mock import AsyncMock,patch
from office.research import research

class ResearchTests(unittest.IsolatedAsyncioTestCase):
    async def test_sources_retained(self):
        sources=[{"url":"https://example.org","title":"Example","snippet":"Sample"}]
        with patch("office.research.search",new_callable=AsyncMock,return_value=sources),patch("office.research.run_task",new_callable=AsyncMock,return_value={"output":"Draft"}) as runner:
            result=await research("test")
            self.assertEqual(result["sources"][0]["url"],sources[0]["url"])
            self.assertEqual(result["verification"],"SEARCH_SNIPPETS_ONLY")
            self.assertEqual(runner.call_args.args[0],"researcher")
    async def test_empty(self):
        with patch("office.research.search",new_callable=AsyncMock,return_value=[]),patch("office.research.run_task",new_callable=AsyncMock) as runner:
            self.assertEqual((await research("test"))["status"],"no_sources")
            runner.assert_not_called()
