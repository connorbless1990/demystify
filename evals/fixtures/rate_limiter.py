import time
from dataclasses import dataclass

@dataclass
class TokenBucket:
    capacity: float
    refill_rate_per_sec: float
    tokens: float
    last_refill: float

    @classmethod
    def create(cls, capacity: float, refill_rate_per_sec: float) -> "TokenBucket":
        return cls(
            capacity=capacity,
            refill_rate_per_sec=refill_rate_per_sec,
            tokens=capacity,
            last_refill=time.monotonic(),
        )

    def _refill(self, now: float) -> None:
        elapsed = max(0.0, now - self.last_refill)
        added = elapsed * self.refill_rate_per_sec
        self.tokens = min(self.capacity, self.tokens + added)
        self.last_refill = now

    def allow(self, cost: float = 1.0, now: float | None = None) -> tuple[bool, float]:
        current = time.monotonic() if now is None else now
        self._refill(current)
        if self.tokens >= cost:
            self.tokens -= cost
            return True, 0.0
        deficit = cost - self.tokens
        retry_after = deficit / self.refill_rate_per_sec if self.refill_rate_per_sec > 0 else float("inf")
        return False, retry_after
