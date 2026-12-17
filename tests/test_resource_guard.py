import unittest
from unittest.mock import patch,MagicMock
from types import SimpleNamespace
from office.resource_guard import snapshot,THRESHOLD

class ResourceTests(unittest.TestCase):
    def test_threshold(self):
        p=MagicMock()
        p.pid=1
        p.children.return_value=[]
        p.memory_info.return_value=SimpleNamespace(rss=THRESHOLD)
        with patch("office.resource_guard.psutil.Process",return_value=p),patch("office.resource_guard.psutil.process_iter",return_value=[]),patch("office.resource_guard.psutil.virtual_memory",return_value=SimpleNamespace(available=4*1024**3,percent=60)):
            self.assertFalse(snapshot()["admit"])
            p.memory_info.return_value=SimpleNamespace(rss=1024)
            self.assertTrue(snapshot()["admit"])
