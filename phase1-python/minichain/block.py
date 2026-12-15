from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Block:
    index: int
    transactions: list[dict[str, Any]]
    previous_hash: str
    timestamp: float = field(default_factory=time.time)
    nonce: int = 0

    def compute_hash(self) -> str:
        raise NotImplementedError(
            "Week 1, Day 2: return a SHA-256 hex digest of this block."
        )

    def to_dict(self) -> dict[str, Any]:
        raise NotImplementedError(
            "Week 1, Day 2: convert this block to a JSON-serializable dict."
        )
