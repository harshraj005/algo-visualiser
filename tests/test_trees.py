"""Pytest suite for BST and tree traversals."""

from algorithms.trees import bst_inorder, bst_postorder, bst_preorder


def test_bst_inorder_is_sorted() -> None:
    """Inorder traversal of a BST yields sorted values."""
    steps = bst_inorder([5, 3, 8, 1, 4])
    assert steps[-1]["visited"] == ["1", "3", "4", "5", "8"]


def test_bst_preorder() -> None:
    """Preorder traversal visits root before subtrees."""
    steps = bst_preorder([5, 3, 8, 1, 4])
    assert steps[-1]["visited"] == ["5", "3", "1", "4", "8"]


def test_bst_postorder() -> None:
    """Postorder traversal visits root after subtrees."""
    steps = bst_postorder([5, 3, 8, 1, 4])
    assert steps[-1]["visited"] == ["1", "4", "3", "8", "5"]


def test_bst_empty_and_single() -> None:
    """Handle empty input and single-node BST."""
    assert "Empty" in bst_inorder([])[0]["message"]
    assert bst_inorder([42])[-1]["visited"] == ["42"]


def test_bst_ignores_duplicates() -> None:
    """Duplicate values are not inserted twice."""
    steps = bst_inorder([5, 3, 5, 3, 8])
    assert steps[-1]["visited"] == ["3", "5", "8"]
