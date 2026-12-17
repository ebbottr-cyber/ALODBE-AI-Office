import unittest
from unittest.mock import patch,AsyncMock
from fastapi import FastAPI
from fastapi.testclient import TestClient
from office.chat_api import router

class ChatTests(unittest.TestCase):
    def test_auth_and_dispatch(self):
        app=FastAPI()
        app.include_router(router)
        with TestClient(app) as client,patch("office.chat_api.authenticate",side_effect=lambda t:t=="test"),patch("office.chat_api.require_capacity"),patch("office.chat_api.run_task",new_callable=AsyncMock,return_value={"output":"ok"}):
            self.assertEqual(client.post("/api/chat",json={"prompt":"hello"}).status_code,401)
            self.assertEqual(client.post("/api/chat",json={"prompt":"hello"},headers={"Authorization":"Bearer test"}).json()["output"],"ok")
