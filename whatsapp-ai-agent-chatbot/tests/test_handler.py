import unittest
import asyncio
from unittest.mock import AsyncMock, patch, MagicMock
from app.whatsapp.handler import MessageHandler

class TestMessageHandler(unittest.TestCase):
    def setUp(self):
        self.handler = MessageHandler()
        self.client = MagicMock()
        self.user_jid = "test_user_777@s.whatsapp.net"

    def test_handle_help_command(self):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

        msg_data = {
            "sender": self.user_jid,
            "text": "!help"
        }

        with patch.object(self.handler, '_send_reply', new_callable=AsyncMock) as mock_send:
            loop.run_until_complete(self.handler.handle_incoming_message(self.client, msg_data))
            mock_send.assert_called_once()
            args, _ = mock_send.call_args
            self.assertIn("🤖 *أوامر بوت الذكاء الاصطناعي*", args[2])

    def test_handle_reset_command(self):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

        msg_data = {
            "sender": self.user_jid,
            "text": "!reset"
        }

        with patch.object(self.handler, '_send_reply', new_callable=AsyncMock) as mock_send:
            loop.run_until_complete(self.handler.handle_incoming_message(self.client, msg_data))
            mock_send.assert_called_once()
            args, _ = mock_send.call_args
            self.assertIn("تم مسح سجل وإعادة ضبط ذاكرة المحادثة بنجاح", args[2])

if __name__ == "__main__":
    unittest.main()
