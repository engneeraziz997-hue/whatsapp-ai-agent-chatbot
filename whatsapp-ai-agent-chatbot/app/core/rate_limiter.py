import time
from typing import Dict, List
from app.config import settings

class RateLimiter:
    """
    Sliding window rate limiter per user to prevent API quota abuse and spamming.
    """
    def __init__(self, max_requests: int = settings.MAX_REQUESTS_PER_MINUTE, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.user_requests: Dict[str, List[float]] = {}

    def is_allowed(self, jid: str) -> bool:
        if not settings.RATE_LIMIT_ENABLED:
            return True

        now = time.time()
        if jid not in self.user_requests:
            self.user_requests[jid] = []

        # Filter out requests older than window_seconds
        self.user_requests[jid] = [t for t in self.user_requests[jid] if now - t < self.window_seconds]

        if len(self.user_requests[jid]) < self.max_requests:
            self.user_requests[jid].append(now)
            return True

        return False

    def remaining_time(self, jid: str) -> int:
        """Returns seconds until the user can send their next request."""
        if jid not in self.user_requests or not self.user_requests[jid]:
            return 0
        oldest = self.user_requests[jid][0]
        remaining = int(self.window_seconds - (time.time() - oldest))
        return max(remaining, 1)

rate_limiter = RateLimiter()
