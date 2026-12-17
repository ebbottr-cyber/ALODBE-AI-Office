import unittest
from unittest.mock import patch,AsyncMock
from fastapi import FastAPI
from fastapi.testclient import TestClient
from office.chat_api import router

class IntegrationTests(unittest.TestCase):
    def test_research_dispatch(self):
        app=FastAPI()
        app.include_router(router)
        with TestClient(app) as c,patch("office.chat_api.authenticate",return_value=True),patch("office.chat_api.require_capacity"),patch("office.chat_api.research",new_callable=AsyncMock,return_value={"status":"no_sources"}) as research:
            h={"Authorization":"Bearer test"}
            self.assertEqual(c.post("/api/chat",headers=h,json={"agent":"personal","prompt":"test","web":True}).status_code,400)
            self.assertEqual(c.post("/api/chat",headers=h,json={"agent":"researcher","prompt":"test","web":True}).json()["status"],"no_sources")
            research.assert_awaited_once()
