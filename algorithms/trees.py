"""Pure Binary Search Tree (BST) insertion and traversal algorithms."""

from dataclasses import dataclass
from typing import Any


@dataclass
class _Node:
    val: int
    left: "_Node | None" = None
    right: "_Node | None" = None


def _insert(root: _Node | None, val: int) -> _Node:
    """Insert val into the BST, ignoring duplicates."""
    if root is None:
        return _Node(val)
    if val < root.val:
        root.left = _insert(root.left, val)
    elif val > root.val:
        root.right = _insert(root.right, val)
    return root


def _collect_structure(root: _Node | None) -> tuple[list[str], list[tuple[str, str]]]:
    """Collect node labels and directed edges from a BST."""
    nodes: list[str] = []
    edges: list[tuple[str, str]] = []

    def walk(node: _Node | None) -> None:
        if node is None:
            return
        nodes.append(str(node.val))
        if node.left is not None:
            edges.append((str(node.val), str(node.left.val)))
            walk(node.left)
        if node.right is not None:
            edges.append((str(node.val), str(node.right.val)))
            walk(node.right)

    walk(root)
    return nodes, edges


def _make_step(
    nodes: list[str],
    edges: list[tuple[str, str]],
    current: str | None = None,
    visited: list[str] | None = None,
    message: str = "",
) -> dict[str, Any]:
    """Build a tree step dict with directed=True for Graphviz."""
    return {
        "nodes": list(nodes),
        "edges": list(edges),
        "directed": True,
        "current": current,
        "visited": list(visited) if visited else [],
        "frontier": [],
        "dist": None,
        "message": message,
    }


def _build_bst(values: list[int]) -> _Node | None:
    """Build a BST from a list of integers."""
    root: _Node | None = None
    for v in values:
        root = _insert(root, v)
    return root


def bst_traversal(values: list[int], order: str) -> list[dict[str, Any]]:
    """Return step-by-step snapshots of BST traversal ('inorder', 'preorder', 'postorder')."""
    if not values:
        return [_make_step([], [], message="Empty input; no BST to traverse.")]

    root = _build_bst(values)
    nodes, edges = _collect_structure(root)
    visited: list[str] = []
    steps: list[dict[str, Any]] = [
        _make_step(nodes, edges, message=f"Built BST; starting {order} traversal.")
    ]

    def traverse(node: _Node | None) -> None:
        if node is None:
            return
        label = str(node.val)
        if order == "preorder":
            steps.append(_make_step(nodes, edges, current=label, visited=visited, message=f"Visit {label}."))
            visited.append(label)
        traverse(node.left)
        if order == "inorder":
            steps.append(_make_step(nodes, edges, current=label, visited=visited, message=f"Visit {label}."))
            visited.append(label)
        traverse(node.right)
        if order == "postorder":
            steps.append(_make_step(nodes, edges, current=label, visited=visited, message=f"Visit {label}."))
            visited.append(label)

    traverse(root)
    steps.append(_make_step(nodes, edges, visited=visited, message=f"{order.capitalize()} traversal: {visited}."))
    return steps


def bst_inorder(values: list[int]) -> list[dict[str, Any]]:
    """Return step-by-step snapshots of BST Inorder traversal."""
    return bst_traversal(values, "inorder")


def bst_preorder(values: list[int]) -> list[dict[str, Any]]:
    """Return step-by-step snapshots of BST Preorder traversal."""
    return bst_traversal(values, "preorder")


def bst_postorder(values: list[int]) -> list[dict[str, Any]]:
    """Return step-by-step snapshots of BST Postorder traversal."""
    return bst_traversal(values, "postorder")
