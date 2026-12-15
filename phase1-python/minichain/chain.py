from __future__ import annotations

from .block import Block


class Blockchain:
    def __init__(self) -> None:
        self.chain: list[Block] = []

    def create_genesis_block(self) -> Block:
        raise NotImplementedError(
            "Week 1, Day 3: create index 0 with previous_hash '0'."
        )

    def latest_block(self) -> Block:
        raise NotImplementedError(
            "Week 1, Day 3: return the last block in the chain."
        )

    def add_block(self, block: Block) -> None:
        raise NotImplementedError(
            "Week 1, Day 3: link the block to the current chain."
        )

    def is_valid(self) -> bool:
        raise NotImplementedError(
            "Week 1, Day 4: recompute hashes and verify index/previous_hash links."
        )
