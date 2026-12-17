import unittest
from unittest.mock import patch
from fastapi import FastAPI
from fastapi.testclient import TestClient
from office.tools_api import router

class ToolsTests(unittest.TestCase):
    def test_download_policy(self):
        app=FastAPI()
        app.include_router(router)
        with TestClient(app) as c,patch("office.chat_api.authenticate",return_value=True):
            self.assertEqual(c.get("/api/tools/artifacts/secret.txt").status_code,401)
            self.assertEqual(c.get("/api/tools/artifacts/secret.txt",headers={"Authorization":"Bearer test"}).status_code,404)
