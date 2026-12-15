from minichain.block import Block
from minichain.chain import Blockchain


def test_block_can_be_created() -> None:
    block = Block(index=0, transactions=[], previous_hash="0")

    assert block.index == 0
    assert block.previous_hash == "0"
    assert block.nonce == 0


def test_chain_starts_empty() -> None:
    chain = Blockchain()

    assert chain.chain == []
