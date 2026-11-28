# Rate Limiter SDK for Python

A lightweight, high-performance thread-safe Token Bucket Rate Limiter in pure Python, suitable for API gateways, microservices, and webhook rate limiting.

## Features
- **Token Bucket Algorithm**: Smooth traffic shaping with configurable capacity and refill rates.
- **Thread-Safe**: Uses `threading.Lock` for concurrent access in multi-threaded web servers.
- **Zero Dependencies**: Pure Python standard library implementation.

## Installation
```bash
pip install rate-limiter-sdk
```

## Quick Start
```python
from rate_limiter_sdk import TokenBucketRateLimiter
import time

# Create a limiter with capacity of 10 tokens and 2 tokens/sec refill rate
limiter = TokenBucketRateLimiter(capacity=10.0, fill_rate_per_sec=2.0)

if limiter.consume(1.0):
    print("Request allowed!")
else:
    print("Rate limit exceeded. Try again later.")
```
