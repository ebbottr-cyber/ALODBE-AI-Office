import unittest
from unittest.mock import patch
from office.search import search

class SearchTests(unittest.IsolatedAsyncioTestCase):
    async def test_empty(self):
        with self.assertRaises(ValueError):
            await search("")
    async def test_unconfigured(self):
        with patch.dict("os.environ", {"ALODBE_SEARXNG_URL": ""}):
            with self.assertRaisesRegex(RuntimeError, "SEARCH_ENDPOINT_NOT_CONFIGURED"):
                await search("urun")
