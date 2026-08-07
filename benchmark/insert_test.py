"""Driver-independent timing helper for the recorded Batch INSERT workflow."""

from collections.abc import Callable, Iterable
from time import perf_counter
from typing import TypeVar


Row = TypeVar("Row")
RECORDED_BATCH_SIZE = 30_000
RECORDED_TOTAL_SECONDS = 11_982.13


def benchmark_batch_insert(
    batches: Iterable[list[Row]],
    insert_batch: Callable[[list[Row]], None],
    commit: Callable[[], None],
) -> float:
    """Time batch insertion, committing after every supplied batch."""
    started = perf_counter()
    for batch in batches:
        insert_batch(batch)
        commit()
    return perf_counter() - started


def main() -> None:
    print(f"Recorded batch size: {RECORDED_BATCH_SIZE:,} rows per commit")
    print(f"Recorded elapsed time: {RECORDED_TOTAL_SECONDS:.2f} s")
    print("TODO: connect the helper to the confirmed MySQL driver and INSERT SQL.")


if __name__ == "__main__":
    main()

