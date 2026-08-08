try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

from typing import List, Dict, Optional
from app.services.ai.base import BaseAIProvider
from app.config import settings
from app.utils.logger import logger
import base64

class OpenAIProvider(BaseAIProvider):
    def __init__(self):
        if OpenAI and settings.OPENAI_API_KEY:
            self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
            self.model_name = settings.OPENAI_MODEL_NAME
        else:
            self.client = None
            if not OpenAI:
                logger.warning("openai module is not installed.")
            else:
                logger.warning("OpenAI API key is not configured.")

    async def generate_response(self, prompt: str, history: Optional[List[Dict[str, str]]] = None) -> str:
        if not self.client:
            return "❌ خطأ: لم يتم ضبط مفتاح OpenAI API Key في ملف .env"

        try:
            messages = []
            if history:
                for item in history:
                    messages.append({"role": item["role"], "content": item["content"]})
            messages.append({"role": "user", "content": prompt})

            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=messages
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            logger.error(f"Error calling OpenAI API: {e}")
            return f"❌ حدث خطأ أثناء الاتصال بنموذج ChatGPT: {str(e)}"

    async def generate_vision_response(self, prompt: str, image_bytes: bytes, mime_type: str = "image/jpeg") -> str:
        if not self.client:
            return "❌ خطأ: لم يتم ضبط مفتاح OpenAI API Key في ملف .env"

        try:
            base64_image = base64.b64encode(image_bytes).decode('utf-8')
            prompt_text = prompt if prompt else "Analyze and describe this image."

            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt_text},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:{mime_type};base64,{base64_image}"
                                },
                            },
                        ],
                    }
                ],
                max_tokens=500,
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            logger.error(f"Error calling OpenAI Vision API: {e}")
            return f"❌ حدث خطأ أثناء تحليل الصورة عبر OpenAI: {str(e)}"

    async def generate_dalle_image(self, prompt: str) -> Optional[str]:
        """Generates image using DALL-E 3 and returns image URL."""
        if not self.client:
            return None

        try:
            response = self.client.images.generate(
                model="dall-e-3",
                prompt=prompt,
                size="1024x1024",
                quality="standard",
                n=1,
            )
            return response.data[0].url
        except Exception as e:
            logger.error(f"Error generating DALL-E image: {e}")
            return None
