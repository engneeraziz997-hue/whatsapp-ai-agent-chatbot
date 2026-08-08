import uvicorn
import socket
from app.config import settings
from app.utils.logger import logger

def is_port_available(port: int) -> bool:
    """Checks if a local TCP port is free to bind."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(('127.0.0.1', port)) != 0

class WhatsAppBotClient:
    """
    Official Meta WhatsApp Cloud API Runner via FastAPI & Uvicorn.
    Automatically detects available ports.
    """
    def __init__(self):
        self.bot_name = settings.BOT_NAME
        self.default_port = settings.WEBHOOK_PORT

    def get_bind_port(self) -> int:
        for p in [self.default_port, 8080, 8081, 5000, 8001]:
            if is_port_available(p):
                return p
        return self.default_port

    def start(self):
        port = self.get_bind_port()
        logger.info(f"Starting {self.bot_name} Meta WhatsApp Cloud API Server...")
        logger.info(f"Port: {port} (Listening on http://0.0.0.0:{port})")
        logger.info(f"Verify Token: {settings.META_VERIFY_TOKEN}")
        logger.info(f"Default Model: {settings.DEFAULT_MODEL}")
        logger.info(f"Access Mode: {settings.ACCESS_MODE}")
        logger.info(f"Interactive API Docs: http://localhost:{port}/docs")

        uvicorn.run("app.whatsapp.webhook:app", host="0.0.0.0", port=port, reload=False)

bot_client = WhatsAppBotClient()
