"""Tests for M1 skeleton: registry structure."""

from registry import REGISTRY


def test_registry_has_five_categories() -> None:
    """Registry includes all MVP categories plus Page Replacement."""
    expected = {"Sorting", "Searching", "Graphs", "Trees", "OS Scheduling", "Page Replacement"}
    assert set(REGISTRY.keys()) == expected


def test_registry_entries_have_required_keys() -> None:
    """Every registered algorithm has fn, info, and render."""
    for algos in REGISTRY.values():
        for entry in algos.values():
            assert callable(entry["fn"])
            assert isinstance(entry["info"], str)
            assert callable(entry["render"])
