import unittest
import time
from app.core.rate_limiter import RateLimiter

class TestRateLimiter(unittest.TestCase):
    def setUp(self):
        # 3 requests allowed per 2 seconds for test
        self.limiter = RateLimiter(max_requests=3, window_seconds=2)
        self.user_jid = "spam_user@s.whatsapp.net"

    def test_rate_limiting_enforcement(self):
        self.assertTrue(self.limiter.is_allowed(self.user_jid)) # Request 1
        self.assertTrue(self.limiter.is_allowed(self.user_jid)) # Request 2
        self.assertTrue(self.limiter.is_allowed(self.user_jid)) # Request 3

        # 4th request should be blocked
        self.assertFalse(self.limiter.is_allowed(self.user_jid))

    def test_rate_limiter_window_reset(self):
        self.limiter.is_allowed(self.user_jid)
        self.limiter.is_allowed(self.user_jid)
        self.limiter.is_allowed(self.user_jid)
        self.assertFalse(self.limiter.is_allowed(self.user_jid))

        # Wait for window to expire
        time.sleep(2.1)

        # Should be allowed again
        self.assertTrue(self.limiter.is_allowed(self.user_jid))

if __name__ == "__main__":
    unittest.main()
