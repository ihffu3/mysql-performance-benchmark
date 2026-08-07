"""Confirmed scale and batching configuration for the Python data generator.

The original row schema and generation rules are not available. This module
therefore exposes a schema-independent batching helper without inventing fields.
"""

from collections.abc import Callable, Iterator
from typing import TypeVar


Row = TypeVar("Row")

TABLE_COUNT = 30
ROWS_PER_TABLE = 10_000_000
TOTAL_RECORDS = TABLE_COUNT * ROWS_PER_TABLE
BATCH_SIZE = 30_000


def iter_batches(
    row_factory: Callable[[int], Row],
    total_rows: int = ROWS_PER_TABLE,
    batch_size: int = BATCH_SIZE,
) -> Iterator[list[Row]]:
    """Yield generated rows in confirmed 30,000-row batches by default."""
    if total_rows < 0:
        raise ValueError("total_rows must be non-negative")
    if batch_size <= 0:
        raise ValueError("batch_size must be positive")

    for start in range(0, total_rows, batch_size):
        stop = min(start + batch_size, total_rows)
        yield [row_factory(index) for index in range(start, stop)]


def main() -> None:
    print(f"Tables: {TABLE_COUNT}")
    print(f"Rows per table: {ROWS_PER_TABLE:,}")
    print(f"Total records: {TOTAL_RECORDS:,}")
    print(f"Rows per commit: {BATCH_SIZE:,}")
    print("TODO: restore the original row schema and data-generation rules.")


if __name__ == "__main__":
    main()

