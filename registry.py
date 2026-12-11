"""Algorithm registry mapping categories and algorithms to functions, info, and renderers."""

from typing import Any

from algorithms.graphs import bfs, dfs, dijkstra
from algorithms.scheduling import fcfs, priority_scheduling, round_robin, sjf
from algorithms.searching import binary_search, linear_search
from algorithms.sorting import bubble_sort
from algorithms.trees import bst_inorder, bst_postorder, bst_preorder
from visuals.bars import render_bars
from visuals.gantt import render_scheduling
from visuals.graph_view import render_graph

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
    "Graphs": {
        "BFS": {
            "fn": bfs,
            "info": "Time: O(V + E) | Space: O(V)",
            "render": render_graph,
        },
        "DFS": {
            "fn": dfs,
            "info": "Time: O(V + E) | Space: O(V)",
            "render": render_graph,
        },
        "Dijkstra": {
            "fn": dijkstra,
            "info": "Time: O((V + E) log V) | Space: O(V)",
            "render": render_graph,
        },
    },
    "Trees": {
        "BST Inorder": {
            "fn": bst_inorder,
            "info": "Time: O(n) | Space: O(h)",
            "render": render_graph,
        },
        "BST Preorder": {
            "fn": bst_preorder,
            "info": "Time: O(n) | Space: O(h)",
            "render": render_graph,
        },
        "BST Postorder": {
            "fn": bst_postorder,
            "info": "Time: O(n) | Space: O(h)",
            "render": render_graph,
        },
    },
    "OS Scheduling": {
        "FCFS": {
            "fn": fcfs,
            "info": "Non-preemptive First-Come, First-Served scheduling.",
            "render": render_scheduling,
        },
        "SJF (Non-preemptive)": {
            "fn": sjf,
            "info": "Non-preemptive Shortest Job First scheduling.",
            "render": render_scheduling,
        },
        "Priority (Non-preemptive)": {
            "fn": priority_scheduling,
            "info": "Non-preemptive Priority scheduling (lower number = higher priority).",
            "render": render_scheduling,
        },
        "Round Robin": {
            "fn": round_robin,
            "info": "Preemptive Round Robin scheduling with a fixed time quantum.",
            "render": render_scheduling,
        },
    },
}
