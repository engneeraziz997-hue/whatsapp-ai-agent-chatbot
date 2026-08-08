import requests
from typing import Optional
from app.config import settings
from app.utils.logger import logger

class ImageProvider:
    """
    Image Generation Service supporting Stability AI & DALL-E.
    """
    @staticmethod
    async def generate_stability_image(prompt: str) -> Optional[bytes]:
        if not settings.STABILITY_API_KEY:
            logger.warning("Stability API key not set.")
            return None

        url = "https://api.stability.ai/v1/generation/stable-diffusion-v1-6/text-to-image"
        headers = {
            "Accept": "image/png",
            "Authorization": f"Bearer {settings.STABILITY_API_KEY}",
            "Content-Type": "application/json"
        }
        body = {
            "text_prompts": [{"text": prompt}],
            "cfg_scale": 7,
            "height": 512,
            "width": 512,
            "samples": 1,
            "steps": 30,
        }

        try:
            response = requests.post(url, headers=headers, json=body, timeout=60)
            if response.status_code == 200:
                return response.content
            else:
                logger.error(f"Stability AI API Error: {response.text}")
                return None
        except Exception as e:
            logger.error(f"Failed to generate Stability AI image: {e}")
            return None
