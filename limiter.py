import time
import threading

class TokenBucketRateLimiter:
    def __init__(self, capacity: float, fill_rate_per_sec: float):
        self.capacity = float(capacity)
        self.fill_rate_per_sec = float(fill_rate_per_sec)
        self.tokens = float(capacity)
        self.last_refill = time.time()
        self.lock = threading.Lock()

    def _refill(self):
        now = time.time()
        elapsed = now - self.last_refill
        if elapsed > 0:
            self.tokens = min(self.capacity, self.tokens + elapsed * self.fill_rate_per_sec)
            self.last_refill = now

    def consume(self, tokens: float = 1.0) -> bool:
        with self.lock:
            self._refill()
            if self.tokens >= tokens:
                self.tokens -= tokens
                return True
            return False

    @property
    def current_tokens(self) -> float:
        with self.lock:
            self._refill()
            return self.tokens
