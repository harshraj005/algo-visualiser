"""Pytest suite for searching algorithms."""

from algorithms.searching import binary_search, linear_search


def test_linear_search_found() -> None:
    """Find an existing target in an unsorted list."""
    steps = linear_search([5, 3, 8, 1, 4], 8)
    assert steps[-1]["sorted"] == [2]
    assert "Found 8 at index 2" in steps[-1]["message"]


def test_linear_search_not_found() -> None:
    """Return not-found message when target is absent."""
    steps = linear_search([5, 3, 8], 99)
    assert steps[-1]["sorted"] == []
    assert "not found" in steps[-1]["message"]


def test_linear_search_empty() -> None:
    """Handle an empty list."""
    steps = linear_search([], 5)
    assert len(steps) == 1
    assert steps[0]["array"] == []
    assert "empty" in steps[0]["message"]


def test_linear_search_single_and_duplicates() -> None:
    """Handle single element and return first match for duplicates."""
    assert linear_search([7], 7)[-1]["sorted"] == [0]
    assert linear_search([2, 4, 4, 6], 4)[-1]["sorted"] == [1]


def test_binary_search_found() -> None:
    """Find target in a sorted list and track low/mid/high."""
    steps = binary_search([1, 3, 4, 5, 8], 4)
    assert steps[-1]["sorted"] == [2]
    assert any(s["mid"] is not None for s in steps)


def test_binary_search_auto_sorts_unsorted_input() -> None:
    """Auto-sort unsorted input and mention it in the step message."""
    source = [8, 1, 5, 3]
    steps = binary_search(source, 5)
    assert source == [8, 1, 5, 3]
    assert "auto-sorted" in steps[0]["message"]
    assert steps[0]["array"] == [1, 3, 5, 8]
    assert steps[-1]["sorted"] == [2]


def test_binary_search_not_found() -> None:
    """Return not-found message when target is absent."""
    steps = binary_search([1, 3, 5, 7], 4)
    assert steps[-1]["sorted"] == []
    assert "not found" in steps[-1]["message"]


def test_binary_search_empty_and_single() -> None:
    """Handle empty and single-element lists."""
    empty_steps = binary_search([], 10)
    assert len(empty_steps) == 1
    assert "empty" in empty_steps[0]["message"]
    assert binary_search([10], 10)[-1]["sorted"] == [0]
