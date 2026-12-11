"""Graphviz DOT renderer for graph and tree algorithm steps."""

from typing import Any

import streamlit as st

COLOR_DEFAULT = "#4C78A8"
COLOR_CURRENT = "#F4C430"
COLOR_VISITED = "#3BB273"
COLOR_FRONTIER = "#9B59B6"


def _node_color(node: str, step: dict[str, Any]) -> str:
    """Pick the fill colour for a node based on the current step state."""
    if node == step.get("current"):
        return COLOR_CURRENT
    if node in step.get("visited", []):
        return COLOR_VISITED
    if node in step.get("frontier", []):
        return COLOR_FRONTIER
    return COLOR_DEFAULT


def build_graph_dot(step: dict[str, Any]) -> str:
    """Convert a graph or tree step dict into a Graphviz DOT string."""
    directed = bool(step.get("directed", False))
    header = "digraph G {" if directed else "graph G {"
    connector = " -> " if directed else " -- "
    lines = [header, '  rankdir=TB;', '  node [shape=circle, style=filled, fontcolor=white];']

    nodes: list[str] = step.get("nodes", [])
    for node in nodes:
        color = _node_color(node, step)
        lines.append(f'  "{node}" [fillcolor="{color}"];')

    for edge in step.get("edges", []):
        if len(edge) == 3:
            u, v, weight = edge
            lines.append(f'  "{u}"{connector}"{v}" [label="{weight}"];')
        else:
            u, v = edge[0], edge[1]
            lines.append(f'  "{u}"{connector}"{v}";')

    lines.append("}")
    return "\n".join(lines)


def render_graph(step: dict[str, Any]) -> None:
    """Render the Graphviz chart, frontier/distance info, and step message."""
    st.graphviz_chart(build_graph_dot(step), use_container_width=True)

    frontier = step.get("frontier", [])
    if frontier:
        st.write(f"**Frontier:** {', '.join(str(x) for x in frontier)}")

    dist = step.get("dist")
    if dist is not None:
        rows = [
            {"Node": node, "Distance": "∞" if d == float("inf") else d}
            for node, d in dist.items()
        ]
        st.table(rows)

    st.info(step.get("message", ""))
