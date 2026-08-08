import httpx
from typing import Optional, Dict, Any
from app.config import settings
from app.utils.logger import logger

class MetaWhatsAppClient:
    """
    Official Meta WhatsApp Cloud API Client.
    Sends messages via https://graph.facebook.com/{version}/{phone_number_id}/messages
    """
    def __init__(self):
        self.phone_number_id = settings.META_PHONE_NUMBER_ID
        self.access_token = settings.META_ACCESS_TOKEN
        self.api_version = settings.META_API_VERSION
        self.base_url = f"https://graph.facebook.com/{self.api_version}/{self.phone_number_id}/messages"

    async def send_message(self, recipient_id: str, text: str) -> bool:
        """Sends text message to recipient phone number."""
        if not self.access_token or not self.phone_number_id:
            logger.warning(f"[Meta API] Phone Number ID or Access Token is missing. Simulated send to {recipient_id}:\n{text[:100]}")
            return False

        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }
        payload = {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": recipient_id,
            "type": "text",
            "text": {"preview_url": False, "body": text}
        }

        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(self.base_url, headers=headers, json=payload)
                if response.status_code == 200:
                    logger.info(f"Successfully sent Meta WhatsApp message to {recipient_id}")
                    return True
                else:
                    logger.error(f"Meta API Error ({response.status_code}): {response.text}")
                    return False
        except Exception as e:
            logger.error(f"Failed to send Meta WhatsApp message: {e}")
            return False

    async def send_image_url(self, recipient_id: str, image_url: str, caption: str = "") -> bool:
        """Sends image URL to recipient phone number."""
        if not self.access_token or not self.phone_number_id:
            logger.warning(f"[Meta API] Image URL simulated send to {recipient_id}: {image_url}")
            return False

        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }
        payload = {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": recipient_id,
            "type": "image",
            "image": {"link": image_url, "caption": caption}
        }

        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(self.base_url, headers=headers, json=payload)
                return response.status_code == 200
        except Exception as e:
            logger.error(f"Failed to send Meta WhatsApp image: {e}")
            return False

meta_client = MetaWhatsAppClient()
