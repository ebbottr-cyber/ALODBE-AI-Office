import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch
from importlib.util import find_spec
from office.artifacts import create

class ArtifactTests(unittest.TestCase):
    def test_invalid(self):
        with self.assertRaises(ValueError):
            create("../exe","Title",["text"])
    @unittest.skipUnless(find_spec("openpyxl"),"optional dependency")
    def test_excel_literal(self):
        from openpyxl import load_workbook
        with tempfile.TemporaryDirectory() as tmp,patch("office.artifacts.ROOT",Path(tmp)):
            result=create("xlsx","Report",["=1+1"])
            book=load_workbook(Path(tmp)/"var"/"artifacts"/result["filename"])
            self.assertEqual(book.active["A2"].data_type,"s")
            book.close()
