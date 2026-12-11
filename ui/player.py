"""Reusable step-by-step playback controls for algorithm visualisations."""

import time
from typing import Any, Callable

import streamlit as st


def _init_state(total_steps: int, state_key: str) -> None:
    """Initialise or reset playback state when the algorithm or step count changes."""
    if st.session_state.get("player_key") != state_key:
        st.session_state["player_key"] = state_key
        st.session_state["step_index"] = 0
        st.session_state["playing"] = False

    if st.session_state["step_index"] >= total_steps:
        st.session_state["step_index"] = max(0, total_steps - 1)


def render_player(
    steps: list[dict[str, Any]],
    render_fn: Callable[[dict[str, Any]], Any],
    state_key: str = "default",
) -> None:
    """Render playback controls and the current step using render_fn."""
    if not steps:
        st.info("No steps to display.")
        return

    total_steps = len(steps)
    _init_state(total_steps, state_key)

    col_prev, col_play, col_next, col_reset = st.columns(4)
    if col_prev.button("Prev", use_container_width=True, disabled=st.session_state["step_index"] <= 0):
        st.session_state["playing"] = False
        st.session_state["step_index"] -= 1

    play_label = "Pause" if st.session_state["playing"] else "Play"
    if col_play.button(play_label, use_container_width=True):
        st.session_state["playing"] = not st.session_state["playing"]
        if st.session_state["playing"] and st.session_state["step_index"] >= total_steps - 1:
            st.session_state["step_index"] = 0

    if col_next.button(
        "Next",
        use_container_width=True,
        disabled=st.session_state["step_index"] >= total_steps - 1,
    ):
        st.session_state["playing"] = False
        st.session_state["step_index"] += 1

    if col_reset.button("Reset", use_container_width=True):
        st.session_state["playing"] = False
        st.session_state["step_index"] = 0

    speed = st.slider("Speed (steps/s)", min_value=0.5, max_value=5.0, value=1.5, step=0.5)

    placeholder = st.empty()
    idx = st.session_state["step_index"]

    if st.session_state["playing"]:
        while st.session_state["step_index"] < total_steps - 1:
            idx = st.session_state["step_index"]
            with placeholder.container():
                st.caption(f"Step {idx + 1} / {total_steps}")
                render_fn(steps[idx])
            time.sleep(1.0 / speed)
            st.session_state["step_index"] += 1

        st.session_state["playing"] = False
        st.rerun()

    with placeholder.container():
        st.caption(f"Step {idx + 1} / {total_steps}")
        render_fn(steps[idx])
