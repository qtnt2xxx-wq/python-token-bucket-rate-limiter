import unittest
import time
from limiter import TokenBucketRateLimiter

class TestTokenBucketRateLimiter(unittest.TestCase):
    def test_initial_capacity(self):
        limiter = TokenBucketRateLimiter(capacity=5.0, fill_rate_per_sec=1.0)
        self.assertAlmostEqual(limiter.current_tokens, 5.0, delta=0.1)

    def test_consume_success(self):
        limiter = TokenBucketRateLimiter(capacity=5.0, fill_rate_per_sec=1.0)
        self.assertTrue(limiter.consume(2.0))
        self.assertAlmostEqual(limiter.current_tokens, 3.0, delta=0.1)

    def test_consume_exceed(self):
        limiter = TokenBucketRateLimiter(capacity=2.0, fill_rate_per_sec=1.0)
        self.assertTrue(limiter.consume(2.0))
        self.assertFalse(limiter.consume(1.0))

    def test_refill(self):
        limiter = TokenBucketRateLimiter(capacity=5.0, fill_rate_per_sec=20.0)
        self.assertTrue(limiter.consume(5.0))
        self.assertAlmostEqual(limiter.current_tokens, 0.0, delta=0.1)
        time.sleep(0.15)
        self.assertGreater(limiter.current_tokens, 1.0)

if __name__ == '__main__':
    unittest.main()
