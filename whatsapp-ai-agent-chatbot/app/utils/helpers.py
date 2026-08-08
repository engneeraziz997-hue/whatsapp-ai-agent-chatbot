import re
from typing import Tuple, Optional

def extract_command_and_prompt(text: str, default_prefix: str = "!") -> Tuple[Optional[str], str]:
    """
    Extracts prefix command (e.g. !gemini, !chatgpt, !dalle, !reset) and prompt from raw text.
    """
    text = text.strip()
    if not text:
        return None, ""

    if text.startswith(default_prefix):
        parts = text.split(maxsplit=1)
        command = parts[0][len(default_prefix):].lower()
        prompt = parts[1] if len(parts) > 1 else ""
        return command, prompt.strip()

    return None, text

def clean_phone_number(jid: str) -> str:
    """
    Cleans WhatsApp JID to plain phone number or identifier.
    e.g. 1234567890@s.whatsapp.net -> 1234567890
    """
    if "@" in jid:
        return jid.split("@")[0]
    return jid
