import unittest
from unittest.mock import patch
from office.model_gateway import OllamaGateway

class GatewayTests(unittest.IsolatedAsyncioTestCase):
    async def test_invalid_context(self):
        with self.assertRaises(ValueError):
            await OllamaGateway().chat("qwen3:4b", [], 99999)

    async def test_pressure_blocks(self):
        with patch("office.model_gateway.resources", return_value={"admit": False}):
            with self.assertRaisesRegex(RuntimeError, "RESOURCE_PRESSURE"):
                await OllamaGateway().chat("qwen3:4b", [])
