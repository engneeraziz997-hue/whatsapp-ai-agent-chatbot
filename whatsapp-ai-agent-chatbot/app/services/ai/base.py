from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional

class BaseAIProvider(ABC):
    """
    Abstract Interface for AI Model Providers (Gemini, OpenAI, Ollama, etc.)
    """
    @abstractmethod
    async def generate_response(self, prompt: str, history: Optional[List[Dict[str, str]]] = None) -> str:
        """Generates a text response from the LLM model."""
        pass

    @abstractmethod
    async def generate_vision_response(self, prompt: str, image_bytes: bytes, mime_type: str = "image/jpeg") -> str:
        """Generates a response from image + text prompt."""
        pass
