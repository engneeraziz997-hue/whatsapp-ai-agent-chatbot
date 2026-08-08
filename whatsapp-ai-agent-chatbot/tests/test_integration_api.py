import unittest
from fastapi.testclient import TestClient
from app.whatsapp.webhook import app
from app.config import settings

class TestIntegrationAPI(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_root_endpoint(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["bot"], settings.BOT_NAME)
        self.assertEqual(data["status"], "online")

    def test_webhook_verification_success(self):
        params = {
            "hub.mode": "subscribe",
            "hub.verify_token": settings.META_VERIFY_TOKEN,
            "hub.challenge": "123456789_test_challenge"
        }
        response = self.client.get("/webhook", params=params)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.text, "123456789_test_challenge")

    def test_webhook_verification_mismatch(self):
        params = {
            "hub.mode": "subscribe",
            "hub.verify_token": "wrong_token",
            "hub.challenge": "123456789_test_challenge"
        }
        response = self.client.get("/webhook", params=params)
        self.assertEqual(response.status_code, 403)

    def test_webhook_direct_browser_access(self):
        response = self.client.get("/webhook")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["status"], "active")

    def test_local_chat_rest_api(self):
        payload = {
            "sender": "966500000000",
            "message": "!help"
        }
        response = self.client.post("/api/chat", json=payload)
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["status"], "processed")
        self.assertEqual(data["sender"], "966500000000")

    def test_meta_inbound_webhook_payload(self):
        meta_payload = {
            "entry": [
                {
                    "changes": [
                        {
                            "value": {
                                "messages": [
                                    {
                                        "from": "966500000000",
                                        "type": "text",
                                        "text": {"body": "!reset"}
                                    }
                                ]
                            }
                        }
                    ]
                }
            ]
        }
        response = self.client.post("/webhook", json=meta_payload)
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["status"], "success")

if __name__ == "__main__":
    unittest.main()
