"""Algorithm registry mapping categories and algorithms to functions, info, and renderers."""

from typing import Any

from algorithms.searching import binary_search, linear_search
from algorithms.sorting import bubble_sort
from visuals.bars import render_bars

REGISTRY: dict[str, dict[str, dict[str, Any]]] = {
    "Sorting": {
        "Bubble Sort": {
            "fn": bubble_sort,
            "info": "Time: O(n^2) worst/avg, O(n) best | Space: O(1)",
            "render": render_bars,
        }
    },
    "Searching": {
        "Linear Search": {
            "fn": linear_search,
            "info": "Time: O(n) worst/avg, O(1) best | Space: O(1)",
            "render": render_bars,
        },
        "Binary Search": {
            "fn": binary_search,
            "info": "Time: O(log n) worst/avg, O(1) best | Space: O(1)",
            "render": render_bars,
        },
    },
    "Graphs": {},
    "Trees": {},
    "OS Scheduling": {},
}
