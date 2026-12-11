"""Streamlit renderer for page replacement steps."""

from typing import Any

import streamlit as st


def render_page_replacement(step: dict[str, Any]) -> None:
    """Render memory frames, hit/fault counters, and step explanation."""
    col1, col2, col3 = st.columns(3)
    col1.metric("Current Page", "-" if step["page"] is None else step["page"])
    col2.metric("Hits", step["hits"])
    col3.metric("Faults", step["faults"])

    frames = step.get("frames", [])
    if frames:
        st.write("**Frames:**", " | ".join(f"`{f}`" for f in frames))
    else:
        st.write("**Frames:** (empty)")

    if step["hit"]:
        st.success(step["message"])
    else:
        st.info(step["message"])
