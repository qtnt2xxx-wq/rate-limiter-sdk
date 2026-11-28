import unittest
import time
from limiter import RateLimiter

class TestRateLimiter(unittest.TestCase):
    def test_capacity(self):
        limiter = RateLimiter(capacity=5, refill_rate=1)
        for _ in range(5):
            self.assertTrue(limiter.acquire(1))
        self.assertFalse(limiter.acquire(1))

    def test_refill(self):
        limiter = RateLimiter(capacity=2, refill_rate=10) # 10 tokens per second
        self.assertTrue(limiter.acquire(2))
        self.assertFalse(limiter.acquire(1))
        time.sleep(0.2) # should refill ~2 tokens
        self.assertTrue(limiter.acquire(1))

if __name__ == '__main__':
    unittest.main()
