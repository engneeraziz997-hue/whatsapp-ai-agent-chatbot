try:
    import ollama
except ImportError:
    ollama = None

from typing import List, Dict, Optional
from app.services.ai.base import BaseAIProvider
from app.config import settings
from app.utils.logger import logger

class OllamaProvider(BaseAIProvider):
    def __init__(self):
        self.model_name = settings.OLLAMA_MODEL_NAME
        self.base_url = settings.OLLAMA_BASE_URL
        if ollama:
            self.client = ollama.Client(host=self.base_url)
        else:
            self.client = None
            logger.warning("ollama module is not installed.")

    async def generate_response(self, prompt: str, history: Optional[List[Dict[str, str]]] = None) -> str:
        try:
            messages = []
            if history:
                for item in history:
                    messages.append({"role": item["role"], "content": item["content"]})
            messages.append({"role": "user", "content": prompt})

            response = self.client.chat(model=self.model_name, messages=messages)
            return response["message"]["content"].strip()
        except Exception as e:
            logger.error(f"Error calling Ollama API: {e}")
            return f"❌ خطأ: تعذر الاتصال بنموذج Ollama المحلي ({self.model_name}). التأكد من تشغيل Ollama."

    async def generate_vision_response(self, prompt: str, image_bytes: bytes, mime_type: str = "image/jpeg") -> str:
        return "❌ نماذج الرؤية غير مفعلة حالياً في خيار Ollama. استخدم !gemini للصور."
