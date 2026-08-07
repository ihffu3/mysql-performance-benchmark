"""Driver-independent timing helper for the three recorded SELECT variants."""

from collections.abc import Callable
from time import perf_counter


RECORDED_RESULTS = {
    "table_scan_without_index": 13.067,
    "indexed_query": 12.678,
    "covering_index_count": 0.546,
}


def benchmark_select(execute_query: Callable[[], object]) -> tuple[object, float]:
    """Execute one supplied query callback and return its result and elapsed time."""
    started = perf_counter()
    result = execute_query()
    return result, perf_counter() - started


def main() -> None:
    for variant, seconds in RECORDED_RESULTS.items():
        print(f"{variant}: {seconds:.3f} s")
    print("TODO: restore the original SELECT statements, indexes, and query plans.")


if __name__ == "__main__":
    main()

