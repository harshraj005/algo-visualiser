"""Pytest suite for sorting algorithms."""

from algorithms.sorting import bubble_sort


def _assert_valid_steps(steps: list[dict], expected: list[int]) -> None:
    """Verify final sorted output and step schema invariants."""
    assert len(steps) >= 1
    assert steps[-1]["array"] == expected
    assert steps[-1]["sorted"] == list(range(len(expected)))
    for step in steps:
        assert "array" in step
        assert "compare" in step
        assert "swap" in step
        assert "sorted" in step
        assert "message" in step


def test_bubble_sort_normal() -> None:
    """Sort a typical unsorted list."""
    data = [5, 3, 8, 1, 4]
    steps = bubble_sort(data)
    _assert_valid_steps(steps, [1, 3, 4, 5, 8])
    assert data == [5, 3, 8, 1, 4]


def test_bubble_sort_empty() -> None:
    """Handle an empty list without crashing."""
    steps = bubble_sort([])
    _assert_valid_steps(steps, [])


def test_bubble_sort_single() -> None:
    """Handle a single-element list."""
    steps = bubble_sort([42])
    _assert_valid_steps(steps, [42])


def test_bubble_sort_duplicates() -> None:
    """Sort a list containing duplicate values."""
    steps = bubble_sort([3, 1, 3, 2, 1])
    _assert_valid_steps(steps, [1, 1, 2, 3, 3])


def test_bubble_sort_already_sorted() -> None:
    """Handle an already-sorted list."""
    steps = bubble_sort([1, 2, 3, 4, 5])
    _assert_valid_steps(steps, [1, 2, 3, 4, 5])


def test_bubble_sort_reversed() -> None:
    """Sort a reverse-ordered list."""
    steps = bubble_sort([5, 4, 3, 2, 1])
    _assert_valid_steps(steps, [1, 2, 3, 4, 5])


def test_bubble_sort_snapshots_are_copies() -> None:
    """Ensure each step stores an independent copy of the array."""
    steps = bubble_sort([3, 2, 1])
    arrays = [s["array"] for s in steps]
    for i in range(len(arrays) - 1):
        assert arrays[i] is not arrays[i + 1]
