"""Pure sorting algorithm implementations returning step-by-step snapshots."""

from typing import Any


def _make_step(
    arr: list[int],
    compare: list[int] | None = None,
    swap: list[int] | None = None,
    sorted_indices: list[int] | None = None,
    message: str = "",
) -> dict[str, Any]:
    """Build a sorting step dict with a fresh copy of the array."""
    return {
        "array": list(arr),
        "compare": list(compare) if compare else [],
        "swap": list(swap) if swap else [],
        "sorted": list(sorted_indices) if sorted_indices else [],
        "low": None,
        "mid": None,
        "high": None,
        "message": message,
    }


def bubble_sort(arr: list[int]) -> list[dict[str, Any]]:
    """Return step-by-step snapshots of Bubble Sort on arr."""
    data = list(arr)
    n = len(data)
    if n == 0:
        return [_make_step(data, message="Array is empty; nothing to sort.")]

    steps: list[dict[str, Any]] = [
        _make_step(data, message="Initial array.")
    ]
    sorted_indices: list[int] = []

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            steps.append(
                _make_step(
                    data,
                    compare=[j, j + 1],
                    sorted_indices=sorted_indices,
                    message=f"Compare {data[j]} and {data[j + 1]}.",
                )
            )
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
                steps.append(
                    _make_step(
                        data,
                        swap=[j, j + 1],
                        sorted_indices=sorted_indices,
                        message=f"Swap {data[j + 1]} and {data[j]} because {data[j + 1]} > {data[j]}.",
                    )
                )
        sorted_indices.append(n - i - 1)
        if not swapped:
            # Remaining prefix is already in order, so mark all indices sorted.
            sorted_indices = list(range(n))
            break

    steps.append(
        _make_step(
            data,
            sorted_indices=list(range(n)),
            message="Array is sorted.",
        )
    )
    return steps
