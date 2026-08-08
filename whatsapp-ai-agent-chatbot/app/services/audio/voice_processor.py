try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

import os
import tempfile
from typing import Optional
from app.config import settings
from app.utils.logger import logger

class VoiceProcessor:
    """
    Handles downloading, converting, and transcribing WhatsApp voice notes via Whisper STT.
    """
    def __init__(self):
        if OpenAI and settings.OPENAI_API_KEY:
            self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        else:
            self.client = None

    async def transcribe_audio_bytes(self, audio_bytes: bytes, file_extension: str = ".ogg") -> Optional[str]:
        if not settings.ENABLE_VOICE_TRANSCRIPTION or not self.client:
            logger.warning("Voice transcription is disabled or OpenAI API key is missing.")
            return None

        temp_path = None
        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix=file_extension) as temp_file:
                temp_file.write(audio_bytes)
                temp_path = temp_file.name

            with open(temp_path, "rb") as audio_file:
                transcription = self.client.audio.transcriptions.create(
                    model="whisper-1",
                    file=audio_file
                )
                return transcription.text.strip()
        except Exception as e:
            logger.error(f"Error transcribing audio: {e}")
            return None
        finally:
            if temp_path and os.path.exists(temp_path):
                try:
                    os.remove(temp_path)
                except Exception:
                    pass

voice_processor = VoiceProcessor()
