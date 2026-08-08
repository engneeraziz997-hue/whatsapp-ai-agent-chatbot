try:
    import google.generativeai as genai
except ImportError:
    genai = None

from typing import List, Dict, Optional
from app.services.ai.base import BaseAIProvider
from app.config import settings
from app.utils.logger import logger
try:
    from PIL import Image
except ImportError:
    Image = None
import io

class GeminiProvider(BaseAIProvider):
    def __init__(self):
        if genai and settings.GEMINI_API_KEY:
            genai.configure(api_key=settings.GEMINI_API_KEY)
            self.model_name = settings.GEMINI_MODEL_NAME
            self.model = genai.GenerativeModel(self.model_name)
        else:
            self.model = None
            if not genai:
                logger.warning("google-generativeai module is not installed.")
            else:
                logger.warning("Gemini API key is not configured.")

    async def generate_response(self, prompt: str, history: Optional[List[Dict[str, str]]] = None) -> str:
        if not self.model:
            return "❌ خطأ: لم يتم ضبط مفتاح Gemini API Key في ملف .env"

        try:
            full_prompt = ""
            if history:
                for item in history:
                    role_name = "المستخدم" if item["role"] == "user" else "المساعد"
                    full_prompt += f"{role_name}: {item['content']}\n"
            full_prompt += f"المستخدم: {prompt}\nالمساعد:"

            response = self.model.generate_content(full_prompt)
            return response.text.strip()
        except Exception as e:
            logger.error(f"Error calling Gemini API: {e}")
            return f"❌ حدث خطأ أثناء الاتصال بنموذج Gemini: {str(e)}"

    async def generate_vision_response(self, prompt: str, image_bytes: bytes, mime_type: str = "image/jpeg") -> str:
        if not self.model:
            return "❌ خطأ: لم يتم ضبط مفتاح Gemini API Key في ملف .env"

        try:
            image = Image.open(io.BytesIO(image_bytes))
            prompt_text = prompt if prompt else "اشرح ما تراه في هذه الصورة بالتفصيل."
            response = self.model.generate_content([prompt_text, image])
            return response.text.strip()
        except Exception as e:
            logger.error(f"Error calling Gemini Vision API: {e}")
            return f"❌ حدث خطأ أثناء تحليل الصورة: {str(e)}"
