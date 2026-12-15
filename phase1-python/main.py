from minichain.chain import Blockchain


def main() -> None:
    chain = Blockchain()
    print("MiniChain scaffold ready.")
    print(f"Blocks in memory: {len(chain.chain)}")
    print("Next: notes/week-01.md and Block.compute_hash().")


if __name__ == "__main__":
    main()
