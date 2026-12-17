import unittest
from unittest.mock import patch
from office.page_research import read_selected
class PageTests(unittest.IsolatedAsyncioTestCase):
    async def test_disabled(self):
        with patch.dict("os.environ",{},clear=True):
            with self.assertRaisesRegex(RuntimeError,"PAGE_READING_DISABLED"):
                await read_selected("https://example.org")
