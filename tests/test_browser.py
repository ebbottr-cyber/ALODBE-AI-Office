import unittest
from importlib.util import find_spec
if find_spec("playwright") is None:
    raise unittest.SkipTest("Optional dependency: playwright")
from unittest.mock import patch
from office.browser import allowed, read_page

class BrowserTests(unittest.IsolatedAsyncioTestCase):
    async def test_allowlist(self):
        with patch.dict("os.environ", {"ALODBE_BROWSER_HOSTS": "example.com"}):
            self.assertTrue(allowed("https://example.com/"))
            self.assertFalse(allowed("http://example.com/"))
            self.assertFalse(allowed("https://example.com.evil.test/"))
            self.assertFalse(allowed("https://example.com:8443/"))
            with self.assertRaises(ValueError):
                await read_page("https://other.test/")
