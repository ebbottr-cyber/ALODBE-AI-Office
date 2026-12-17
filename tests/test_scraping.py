import unittest
from importlib.util import find_spec
if find_spec("scrapling") is None:
    raise unittest.SkipTest("Optional dependency: scrapling")
from office.scraping import extract_html, MAX_HTML_BYTES

class ScrapingTests(unittest.TestCase):
    def test_extract(self):
        result = extract_html("<html><head><title>Test</title></head><body><h1>Product</h1><p>Price 100</p></body></html>")
        self.assertEqual(result["title"], "Test")
        self.assertIn("Price 100", result["text"])
        self.assertTrue(result["untrusted"])
    def test_size(self):
        with self.assertRaises(ValueError):
            extract_html("x" * (MAX_HTML_BYTES + 1))
