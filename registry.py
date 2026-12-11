"""Algorithm registry mapping categories and algorithms to functions, info, and renderers."""

from typing import Any

from algorithms.graphs import bfs, dfs, dijkstra
from algorithms.page_replacement import fifo_page_replacement, lru_page_replacement
from algorithms.scheduling import fcfs, priority_scheduling, round_robin, sjf
from algorithms.searching import binary_search, linear_search
from algorithms.sorting import bubble_sort
from algorithms.trees import bst_inorder, bst_postorder, bst_preorder
from visuals.bars import render_bars
from visuals.gantt import render_scheduling
from visuals.graph_view import render_graph
from visuals.page_view import render_page_replacement

REGISTRY: dict[str, dict[str, dict[str, Any]]] = {
    "Sorting": {
        "Bubble Sort": {
            "fn": bubble_sort,
            "info": "Time: O(n^2) worst/avg, O(n) best | Space: O(1)",
            "how": "Repeatedly steps through the list, compares adjacent elements, and swaps them if they are in the wrong order.",
            "render": render_bars,
        }
    },
    "Searching": {
        "Linear Search": {
            "fn": linear_search,
            "info": "Time: O(n) worst/avg, O(1) best | Space: O(1)",
            "how": "Checks each element from left to right until the target value is found or the list ends.",
            "render": render_bars,
        },
        "Binary Search": {
            "fn": binary_search,
            "info": "Time: O(log n) worst/avg, O(1) best | Space: O(1)",
            "how": "Repeatedly halves a sorted search range by comparing the middle element with the target.",
            "render": render_bars,
        },
    },
    "Graphs": {
        "BFS": {
            "fn": bfs,
            "info": "Time: O(V + E) | Space: O(V)",
            "how": "Explores the graph level by level from the start node using a FIFO queue.",
            "render": render_graph,
        },
        "DFS": {
            "fn": dfs,
            "info": "Time: O(V + E) | Space: O(V)",
            "how": "Explores as far as possible along each branch before backtracking using a stack.",
            "render": render_graph,
        },
        "Dijkstra": {
            "fn": dijkstra,
            "info": "Time: O((V + E) log V) | Space: O(V)",
            "how": "Greedily selects the unvisited node with the smallest known distance and relaxes its neighbours.",
            "render": render_graph,
        },
    },
    "Trees": {
        "BST Inorder": {
            "fn": bst_inorder,
            "info": "Time: O(n) | Space: O(h)",
            "how": "Visits Left subtree, then Root, then Right subtree, producing sorted order on a BST.",
            "render": render_graph,
        },
        "BST Preorder": {
            "fn": bst_preorder,
            "info": "Time: O(n) | Space: O(h)",
            "how": "Visits Root first, then Left subtree, then Right subtree.",
            "render": render_graph,
        },
        "BST Postorder": {
            "fn": bst_postorder,
            "info": "Time: O(n) | Space: O(h)",
            "how": "Visits Left subtree, then Right subtree, then Root last.",
            "render": render_graph,
        },
    },
    "OS Scheduling": {
        "FCFS": {
            "fn": fcfs,
            "info": "Non-preemptive | Time: O(n log n) | Space: O(n)",
            "how": "Runs processes strictly in the order they arrive in the ready queue.",
            "render": render_scheduling,
        },
        "SJF (Non-preemptive)": {
            "fn": sjf,
            "info": "Non-preemptive | Time: O(n^2) | Space: O(n)",
            "how": "Among all arrived processes, picks the one with the smallest burst time.",
            "render": render_scheduling,
        },
        "Priority (Non-preemptive)": {
            "fn": priority_scheduling,
            "info": "Non-preemptive | Time: O(n^2) | Space: O(n)",
            "how": "Among all arrived processes, picks the one with the highest priority (lowest priority number).",
            "render": render_scheduling,
        },
        "Round Robin": {
            "fn": round_robin,
            "info": "Preemptive | Time: O(n * total_burst / q) | Space: O(n)",
            "how": "Gives each ready process a fixed time quantum in cyclic order, preempting unfinished ones.",
            "render": render_scheduling,
        },
    },
    "Page Replacement": {
        "FIFO": {
            "fn": fifo_page_replacement,
            "info": "Time: O(n) | Space: O(capacity)",
            "how": "Evicts the oldest page currently in memory using a FIFO queue.",
            "render": render_page_replacement,
        },
        "LRU": {
            "fn": lru_page_replacement,
            "info": "Time: O(n * capacity) | Space: O(capacity)",
            "how": "Evicts the page that has not been used for the longest time.",
            "render": render_page_replacement,
        },
    },
}
