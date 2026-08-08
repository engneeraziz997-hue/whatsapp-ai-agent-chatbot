import os
from typing import Set
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    BOT_NAME: str = os.getenv("BOT_NAME", "WhatsApp AI Agent")
    DEFAULT_MODEL: str = os.getenv("DEFAULT_MODEL", "gemini")
    PREFIX_ENABLED: bool = os.getenv("PREFIX_ENABLED", "true").lower() == "true"
    DEFAULT_PREFIX: str = os.getenv("DEFAULT_PREFIX", "!")
    
    # Meta WhatsApp Cloud API Settings
    META_PHONE_NUMBER_ID: str = os.getenv("META_PHONE_NUMBER_ID", "")
    META_ACCESS_TOKEN: str = os.getenv("META_ACCESS_TOKEN", "")
    META_VERIFY_TOKEN: str = os.getenv("META_VERIFY_TOKEN", "whatsapp_ai_agent_verify_token")
    META_API_VERSION: str = os.getenv("META_API_VERSION", "v19.0")
    WEBHOOK_PORT: int = int(os.getenv("WEBHOOK_PORT", "8000"))

    # Access Control
    ACCESS_MODE: str = os.getenv("ACCESS_MODE", "public")  # "public" or "whitelist"
    ADMIN_NUMBERS: str = os.getenv("ADMIN_NUMBERS", "")
    WHITELIST_NUMBERS: str = os.getenv("WHITELIST_NUMBERS", "")

    # Rate Limiting
    RATE_LIMIT_ENABLED: bool = os.getenv("RATE_LIMIT_ENABLED", "true").lower() == "true"
    MAX_REQUESTS_PER_MINUTE: int = int(os.getenv("MAX_REQUESTS_PER_MINUTE", "10"))

    # API Keys
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    STABILITY_API_KEY: str = os.getenv("STABILITY_API_KEY", "")

    # Models Name
    GEMINI_MODEL_NAME: str = os.getenv("GEMINI_MODEL_NAME", "gemini-1.5-flash")
    OPENAI_MODEL_NAME: str = os.getenv("OPENAI_MODEL_NAME", "gpt-4o-mini")
    OLLAMA_BASE_URL: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    OLLAMA_MODEL_NAME: str = os.getenv("OLLAMA_MODEL_NAME", "llama3")

    # Audio
    ENABLE_VOICE_TRANSCRIPTION: bool = os.getenv("ENABLE_VOICE_TRANSCRIPTION", "true").lower() == "true"

    # Log
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"

    def get_admin_list(self) -> Set[str]:
        if not self.ADMIN_NUMBERS:
            return set()
        return {num.strip() for num in self.ADMIN_NUMBERS.split(",") if num.strip()}

    def get_whitelist_set(self) -> Set[str]:
        if not self.WHITELIST_NUMBERS:
            return set()
        return {num.strip() for num in self.WHITELIST_NUMBERS.split(",") if num.strip()}

settings = Settings()
