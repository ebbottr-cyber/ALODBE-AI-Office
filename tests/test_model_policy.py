import unittest
from unittest.mock import patch
from office.model_policy import settings,default_model

class ModelPolicyTests(unittest.TestCase):
    def test_default(self):
        with patch.dict("os.environ",{},clear=True):
            self.assertEqual(default_model(),"qwen3:4b")
            self.assertEqual(settings("qwen3:8b")["num_thread"],6)
    def test_reject(self):
        with self.assertRaises(ValueError):
            settings("unknown")
        with patch.dict("os.environ",{"ALODBE_MODEL_THREADS":"99"}):
            with self.assertRaises(ValueError):
                settings("qwen3:4b")
