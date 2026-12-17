import unittest
from unittest.mock import patch
from office.hermes_adapter import probe
class HermesAdapterTests(unittest.IsolatedAsyncioTestCase):
    async def test_disabled(self):
        with patch.dict("os.environ",{},clear=True):
            self.assertEqual((await probe())["status"],"disabled")
    async def test_missing(self):
        with patch.dict("os.environ",{"ALODBE_HERMES_PROBE":"1"}),patch("office.hermes_adapter.require_capacity"),patch("office.hermes_adapter.shutil.which",return_value=None):
            self.assertEqual((await probe())["status"],"not_installed")
