"""Pure graph algorithm implementations (BFS, DFS, Dijkstra)."""

import heapq
from collections import defaultdict, deque
from typing import Any


def _build_adj(edges: list[tuple[str, str]]) -> tuple[dict[str, list[str]], list[str]]:
    """Build an undirected adjacency list and sorted node list."""
    adj: dict[str, list[str]] = defaultdict(list)
    nodes: set[str] = set()
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
        nodes.add(u)
        nodes.add(v)
    for node in adj:
        adj[node].sort()
    return adj, sorted(nodes)


def _make_step(
    nodes: list[str],
    edges: list[tuple[str, ...]],
    current: str | None = None,
    visited: list[str] | None = None,
    frontier: list[str] | None = None,
    dist: dict[str, float | int] | None = None,
    message: str = "",
) -> dict[str, Any]:
    """Build a graph step dict with fresh copies of collections."""
    return {
        "nodes": list(nodes),
        "edges": [tuple(e) for e in edges],
        "directed": False,
        "current": current,
        "visited": list(visited) if visited else [],
        "frontier": list(frontier) if frontier else [],
        "dist": dict(dist) if dist is not None else None,
        "message": message,
    }


def bfs(edges: list[tuple[str, str]], start: str) -> list[dict[str, Any]]:
    """Return step-by-step snapshots of Breadth-First Search from start."""
    adj, nodes = _build_adj(edges)
    if not nodes or start not in nodes:
        return [_make_step(nodes, edges, message=f"Start node '{start}' not found in graph.")]

    visited: list[str] = []
    seen: set[str] = {start}
    queue: deque[str] = deque([start])
    steps: list[dict[str, Any]] = [
        _make_step(nodes, edges, frontier=list(queue), message=f"Start BFS at {start}.")
    ]

    while queue:
        node = queue.popleft()
        steps.append(
            _make_step(
                nodes,
                edges,
                current=node,
                visited=visited,
                frontier=list(queue),
                message=f"Visit {node}.",
            )
        )
        visited.append(node)
        for nbr in adj[node]:
            if nbr not in seen:
                seen.add(nbr)
                queue.append(nbr)
        steps.append(
            _make_step(
                nodes,
                edges,
                current=node,
                visited=visited,
                frontier=list(queue),
                message=f"Finished {node}; queue: {list(queue)}.",
            )
        )

    steps.append(_make_step(nodes, edges, visited=visited, message=f"BFS complete: {visited}."))
    return steps


def dfs(edges: list[tuple[str, str]], start: str) -> list[dict[str, Any]]:
    """Return step-by-step snapshots of Depth-First Search from start."""
    adj, nodes = _build_adj(edges)
    if not nodes or start not in nodes:
        return [_make_step(nodes, edges, message=f"Start node '{start}' not found in graph.")]

    visited: list[str] = []
    seen: set[str] = set()
    stack: list[str] = [start]
    steps: list[dict[str, Any]] = [
        _make_step(nodes, edges, frontier=list(stack), message=f"Start DFS at {start}.")
    ]

    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        steps.append(
            _make_step(
                nodes,
                edges,
                current=node,
                visited=visited,
                frontier=list(stack),
                message=f"Visit {node}.",
            )
        )
        visited.append(node)
        for nbr in reversed(adj[node]):
            if nbr not in seen:
                stack.append(nbr)
        steps.append(
            _make_step(
                nodes,
                edges,
                current=node,
                visited=visited,
                frontier=list(stack),
                message=f"Finished {node}; stack: {list(stack)}.",
            )
        )

    steps.append(_make_step(nodes, edges, visited=visited, message=f"DFS complete: {visited}."))
    return steps


def dijkstra(edges: list[tuple[str, str, int]], start: str) -> list[dict[str, Any]]:
    """Return step-by-step snapshots of Dijkstra's shortest path from start."""
    adj: dict[str, list[tuple[str, int]]] = defaultdict(list)
    nodes_set: set[str] = set()
    for u, v, w in edges:
        if w < 0:
            raise ValueError(f"Negative edge weight {w} on {u}-{v} is not allowed in Dijkstra.")
        adj[u].append((v, w))
        adj[v].append((u, w))
        nodes_set.add(u)
        nodes_set.add(v)

    nodes = sorted(nodes_set)
    if not nodes or start not in nodes:
        return [_make_step(nodes, edges, message=f"Start node '{start}' not found in graph.")]

    dist: dict[str, float | int] = {n: float("inf") for n in nodes}
    dist[start] = 0
    visited: list[str] = []
    pq: list[tuple[int, str]] = [(0, start)]
    steps: list[dict[str, Any]] = [
        _make_step(
            nodes,
            edges,
            frontier=[start],
            dist=dist,
            message=f"Initialise distances from {start}.",
        )
    ]

    while pq:
        cur_d, u = heapq.heappop(pq)
        if u in visited:
            continue
        steps.append(
            _make_step(
                nodes,
                edges,
                current=u,
                visited=visited,
                frontier=[n for _, n in pq if n not in visited],
                dist=dist,
                message=f"Select {u} with shortest known distance {cur_d}.",
            )
        )
        visited.append(u)
        for v, w in adj[u]:
            if v not in visited and cur_d + w < dist[v]:
                dist[v] = cur_d + w
                heapq.heappush(pq, (int(dist[v]), v))
        steps.append(
            _make_step(
                nodes,
                edges,
                current=u,
                visited=visited,
                frontier=[n for _, n in pq if n not in visited],
                dist=dist,
                message=f"Relaxed neighbours of {u}.",
            )
        )

    steps.append(
        _make_step(
            nodes,
            edges,
            visited=visited,
            dist=dist,
            message="Dijkstra complete.",
        )
    )
    return steps
