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
    st.caption(entry["info"])

    if "array_input" not in st.session_state:
        st.session_state["array_input"] = "5, 3, 8, 1, 4"

    size = st.sidebar.slider("Random array size", min_value=2, max_value=30, value=8)
    if st.sidebar.button("Random", use_container_width=True):
        nums = [random.randint(1, 99) for _ in range(size)]
        st.session_state["array_input"] = ", ".join(str(n) for n in nums)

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
