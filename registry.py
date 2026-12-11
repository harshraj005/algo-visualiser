"""Algorithm registry mapping categories and algorithms to functions, info, and renderers."""

from typing import Any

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
    "Searching": {},
    "Graphs": {},
    "Trees": {},
    "OS Scheduling": {},
}
