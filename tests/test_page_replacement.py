"""Pytest suite for FIFO and LRU page replacement algorithms."""

import pytest

from algorithms.page_replacement import fifo_page_replacement, lru_page_replacement


def test_fifo_page_replacement() -> None:
    """Verify FIFO page faults and hits on standard reference string."""
    pages = [7, 0, 1, 2, 0, 3, 0, 4]
    steps = fifo_page_replacement(pages, capacity=3)
    assert steps[-1]["faults"] == 7
    assert steps[-1]["hits"] == 1


def test_lru_page_replacement() -> None:
    """Verify LRU page faults and hits on standard reference string."""
    pages = [7, 0, 1, 2, 0, 3, 0, 4]
    steps = lru_page_replacement(pages, capacity=3)
    assert steps[-1]["faults"] == 6
    assert steps[-1]["hits"] == 2


def test_page_replacement_empty_and_all_hits() -> None:
    """Handle empty input and repeated single page."""
    assert fifo_page_replacement([], 3)[0]["faults"] == 0
    steps = lru_page_replacement([1, 1, 1], 1)
    assert steps[-1]["faults"] == 1
    assert steps[-1]["hits"] == 2


def test_page_replacement_invalid_capacity() -> None:
    """Reject capacity less than 1."""
    with pytest.raises(ValueError):
        fifo_page_replacement([1, 2], 0)
    with pytest.raises(ValueError):
        lru_page_replacement([1, 2], 0)
