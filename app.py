"""Entry point for the Algorithm Visualiser Streamlit app."""

import random

import streamlit as st

from registry import REGISTRY
from ui.player import render_player


def _parse_numbers(raw: str) -> list[int] | None:
    """Parse comma-separated integers, showing st.error on invalid input."""
    parts = [p.strip() for p in raw.split(",") if p.strip()]
    if not parts:
        st.error("Please enter at least one integer.")
        return None
    if len(parts) > 30:
        st.error("Please enter at most 30 numbers.")
        return None
    try:
        return [int(p) for p in parts]
    except ValueError:
        st.error("Invalid input: please enter comma-separated integers only.")
        return None


def _parse_edges(raw: str, weighted: bool) -> list[tuple] | None:
    """Parse edge list like 'A-B, A-C' or weighted 'A-B:4', max 10 nodes."""
    parts = [p.strip() for p in raw.split(",") if p.strip()]
    if not parts:
        st.error("Please enter at least one edge.")
        return None
    edges: list[tuple] = []
    nodes: set[str] = set()
    for part in parts:
        if "-" not in part:
            st.error(f"Invalid edge '{part}'. Use format A-B" + (" or A-B:4." if weighted else "."))
            return None
        left, right = part.split("-", 1)
        u = left.strip()
        if weighted:
            if ":" not in right:
                st.error(f"Weighted edge '{part}' must include ':weight', e.g. A-B:4.")
                return None
            v_str, w_str = right.split(":", 1)
            v = v_str.strip()
            try:
                w = int(w_str.strip())
            except ValueError:
                st.error(f"Invalid weight in '{part}'.")
                return None
            edges.append((u, v, w))
        else:
            v = right.strip()
            edges.append((u, v))
        nodes.update([u, v])
    if len(nodes) > 10:
        st.error("Please use at most 10 nodes.")
        return None
    return edges


def main() -> None:
    """Wire sidebar selectors, input controls, and the step player."""
    st.set_page_config(page_title="Algorithm Visualiser", layout="wide")
    st.title("Algorithm Visualiser")

    category = st.sidebar.radio("Category", list(REGISTRY.keys()))
    algos = REGISTRY.get(category, {})
    if not algos:
        st.info(f"No algorithms implemented yet for {category}.")
        return

    algo_name = st.sidebar.selectbox("Algorithm", list(algos.keys()))
    entry = algos[algo_name]
    st.sidebar.info(entry["info"])
    with st.expander("How this algorithm works"):
        st.write(entry["how"])

    if category == "OS Scheduling":
        default_procs = [
            {"pid": "P1", "arrival": 0, "burst": 5, "priority": 2},
            {"pid": "P2", "arrival": 1, "burst": 3, "priority": 1},
            {"pid": "P3", "arrival": 2, "burst": 4, "priority": 3},
        ]
        edited = st.data_editor(default_procs, num_rows="dynamic", key="proc_table")
        if not edited or len(edited) > 10:
            st.error("Please provide between 1 and 10 processes.")
            return
        try:
            if algo_name == "Round Robin":
                quantum = int(st.number_input("Time Quantum", min_value=1, value=2, step=1))
                result = entry["fn"](edited, quantum)
            else:
                result = entry["fn"](edited)
        except (ValueError, KeyError, TypeError) as exc:
            st.error(f"Invalid process table: {exc}")
            return
        entry["render"](result)
        return

    if category == "Page Replacement":
        raw_pages = st.text_input("Page reference string (comma-separated)", value="7, 0, 1, 2, 0, 3, 0, 4")
        capacity = int(st.number_input("Frame capacity", min_value=1, max_value=10, value=3, step=1))
        pages = _parse_numbers(raw_pages)
        if pages is None:
            return
        steps = entry["fn"](pages, capacity)
        render_player(steps, entry["render"], state_key=f"{category}:{algo_name}:{raw_pages}:{capacity}")
        return

    if category == "Graphs":
        weighted = algo_name == "Dijkstra"
        default_edges = "A-B:4, A-C:2, B-D:5, C-D:1" if weighted else "A-B, A-C, B-D, C-E"
        raw_edges = st.text_input("Edges (comma-separated)", value=default_edges)
        start = st.text_input("Start node", value="A").strip()
        edges = _parse_edges(raw_edges, weighted=weighted)
        if edges is None or not start:
            return
        try:
            steps = entry["fn"](edges, start)
        except ValueError as exc:
            st.error(str(exc))
            return
        render_player(steps, entry["render"], state_key=f"{category}:{algo_name}:{raw_edges}:{start}")
        return

    if "array_input" not in st.session_state:
        st.session_state["array_input"] = "5, 3, 8, 1, 4"
    size = st.sidebar.slider("Random array size", min_value=2, max_value=30, value=8)
    if st.sidebar.button("Random", use_container_width=True):
        st.session_state["array_input"] = ", ".join(str(random.randint(1, 99)) for _ in range(size))

    raw_input = st.text_input("Numbers (comma-separated)", key="array_input")
    arr = _parse_numbers(raw_input)
    if arr is None:
        return

    if category == "Searching":
        target = int(st.number_input("Target value", value=arr[0], step=1))
        steps = entry["fn"](arr, target)
        state_key = f"{category}:{algo_name}:{raw_input}:{target}"
    else:
        steps = entry["fn"](arr)
        state_key = f"{category}:{algo_name}:{raw_input}"

    render_player(steps, entry["render"], state_key=state_key)


if __name__ == "__main__":
    main()
