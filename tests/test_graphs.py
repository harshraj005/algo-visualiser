"""Pytest suite for graph algorithms (BFS, DFS, Dijkstra)."""

import pytest

from algorithms.graphs import bfs, dfs, dijkstra


def test_bfs_order() -> None:
    """BFS visits nodes level by level."""
    edges = [("A", "B"), ("A", "C"), ("B", "D"), ("C", "E")]
    steps = bfs(edges, "A")
    assert steps[-1]["visited"] == ["A", "B", "C", "D", "E"]


def test_dfs_order() -> None:
    """DFS visits nodes depth-first."""
    edges = [("A", "B"), ("A", "C"), ("B", "D"), ("C", "E")]
    steps = dfs(edges, "A")
    assert steps[-1]["visited"] == ["A", "B", "D", "C", "E"]


def test_bfs_dfs_missing_start() -> None:
    """Handle missing start node gracefully."""
    edges = [("A", "B")]
    assert "not found" in bfs(edges, "Z")[0]["message"]
    assert "not found" in dfs(edges, "Z")[0]["message"]


def test_dijkstra_shortest_paths() -> None:
    """Dijkstra computes shortest distances from start."""
    edges = [("A", "B", 4), ("A", "C", 2), ("B", "D", 5), ("C", "D", 1)]
    steps = dijkstra(edges, "A")
    assert steps[-1]["dist"] == {"A": 0, "B": 4, "C": 2, "D": 3}


def test_dijkstra_unreachable_node() -> None:
    """Dijkstra keeps unreachable nodes at infinity."""
    edges = [("A", "B", 3), ("C", "D", 1)]
    steps = dijkstra(edges, "A")
    assert steps[-1]["dist"]["C"] == float("inf")
    assert steps[-1]["dist"]["D"] == float("inf")


def test_dijkstra_rejects_negative_weights() -> None:
    """Dijkstra raises ValueError on negative edge weights."""
    with pytest.raises(ValueError, match="Negative edge weight"):
        dijkstra([("A", "B", -2)], "A")
