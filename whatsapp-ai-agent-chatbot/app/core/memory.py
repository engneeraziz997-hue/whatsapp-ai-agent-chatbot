from typing import Dict, List, Any
import time

class ConversationMemory:
    """
    Manages multi-turn conversation history per WhatsApp user (JID).
    Provides sliding context buffer for LLM prompts.
    """
    def __init__(self, max_messages_per_user: int = 20):
        self.max_messages = max_messages_per_user
        # Structure: { jid: [ {"role": "user"/"assistant", "content": "text", "timestamp": float} ] }
        self._history: Dict[str, List[Dict[str, Any]]] = {}

    def add_user_message(self, jid: str, content: str):
        self._ensure_user(jid)
        self._history[jid].append({
            "role": "user",
            "content": content,
            "timestamp": time.time()
        })
        self._trim(jid)

    def add_assistant_message(self, jid: str, content: str):
        self._ensure_user(jid)
        self._history[jid].append({
            "role": "assistant",
            "content": content,
            "timestamp": time.time()
        })
        self._trim(jid)

    def get_history(self, jid: str) -> List[Dict[str, Any]]:
        return self._history.get(jid, [])

    def get_formatted_context(self, jid: str) -> List[Dict[str, str]]:
        """Returns clean role/content list suitable for OpenAI / Gemini calls."""
        history = self.get_history(jid)
        return [{"role": item["role"], "content": item["content"]} for item in history]

    def clear(self, jid: str):
        """Clears memory for a specific user."""
        if jid in self._history:
            self._history[jid] = []

    def _ensure_user(self, jid: str):
        if jid not in self._history:
            self._history[jid] = []

    def _trim(self, jid: str):
        if len(self._history[jid]) > self.max_messages:
            self._history[jid] = self._history[jid][-self.max_messages:]

memory_manager = ConversationMemory()
