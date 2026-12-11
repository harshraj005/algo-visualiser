"""Pure searching algorithm implementations returning step-by-step snapshots."""

from typing import Any


def _make_step(
    arr: list[int],
    compare: list[int] | None = None,
    sorted_indices: list[int] | None = None,
    low: int | None = None,
    mid: int | None = None,
    high: int | None = None,
    message: str = "",
) -> dict[str, Any]:
    """Build a searching step dict with a fresh copy of the array."""
    return {
        "array": list(arr),
        "compare": list(compare) if compare else [],
        "swap": [],
        "sorted": list(sorted_indices) if sorted_indices else [],
        "low": low,
        "mid": mid,
        "high": high,
        "message": message,
    }


def linear_search(arr: list[int], target: int) -> list[dict[str, Any]]:
    """Return step-by-step snapshots of Linear Search for target in arr."""
    data = list(arr)
    if not data:
        return [_make_step(data, message=f"Array is empty; {target} not found.")]

    steps: list[dict[str, Any]] = [
        _make_step(data, message=f"Searching for {target} from left to right.")
    ]
    for idx, val in enumerate(data):
        steps.append(
            _make_step(
                data,
                compare=[idx],
                message=f"Check index {idx}: value is {val}.",
            )
        )
        if val == target:
            steps.append(
                _make_step(
                    data,
                    sorted_indices=[idx],
                    message=f"Found {target} at index {idx}.",
                )
            )
            return steps

    steps.append(_make_step(data, message=f"{target} not found in array."))
    return steps


def binary_search(arr: list[int], target: int) -> list[dict[str, Any]]:
    """Return step-by-step snapshots of Binary Search for target in arr."""
    data = list(arr)
    if not data:
        return [_make_step(data, message=f"Array is empty; {target} not found.")]

    steps: list[dict[str, Any]] = []
    if data != sorted(data):
        data.sort()
        steps.append(
            _make_step(
                data,
                message=f"Input was unsorted; auto-sorted array before searching for {target}.",
            )
        )
    else:
        steps.append(
            _make_step(data, message=f"Array is sorted; searching for {target}.")
        )

    low = 0
    high = len(data) - 1
    while low <= high:
        mid = (low + high) // 2
        steps.append(
            _make_step(
                data,
                low=low,
                mid=mid,
                high=high,
                message=f"low={low}, mid={mid}, high={high}: compare {data[mid]} with {target}.",
            )
        )
        if data[mid] == target:
            steps.append(
                _make_step(
                    data,
                    sorted_indices=[mid],
                    low=low,
                    high=high,
                    message=f"Found {target} at index {mid}.",
                )
            )
            return steps
        if data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    steps.append(_make_step(data, message=f"{target} not found in array."))
    return steps
