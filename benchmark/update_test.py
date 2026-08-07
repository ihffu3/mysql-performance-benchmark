"""Driver-independent timing helper for the recorded UPDATE test."""

from collections.abc import Callable
from time import perf_counter


INITIAL_PRECISION = "DECIMAL(12,2)"
CORRECTED_PRECISION = "DECIMAL(14,4)"
RECORDED_TOTAL_SECONDS = 144.76


def benchmark_update(execute_update: Callable[[], object]) -> tuple[object, float]:
    """Execute one supplied update callback and return its result and elapsed time."""
    started = perf_counter()
    result = execute_update()
    return result, perf_counter() - started


def main() -> None:
    print(f"Initial precision: {INITIAL_PRECISION} (data-truncation warnings)")
    print(f"Corrected precision: {CORRECTED_PRECISION}")
    print(f"Recorded update time: {RECORDED_TOTAL_SECONDS:.2f} s")
    print("TODO: restore the original UPDATE statement and affected-row count.")


if __name__ == "__main__":
    main()

