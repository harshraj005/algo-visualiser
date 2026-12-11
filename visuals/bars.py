"""Plotly bar chart renderer for sorting and searching steps."""

from typing import Any

import plotly.graph_objects as go
import streamlit as st

COLOR_DEFAULT = "#4C78A8"
COLOR_COMPARE = "#F4C430"
COLOR_SWAP = "#E4572E"
COLOR_SORTED = "#3BB273"
COLOR_RANGE = "#9B59B6"


def build_bars_figure(step: dict[str, Any]) -> go.Figure:
    """Create a colour-coded Plotly bar chart for a single sorting/searching step."""
    arr: list[int] = step.get("array", [])
    compare = set(step.get("compare", []))
    swap = set(step.get("swap", []))
    sorted_idx = set(step.get("sorted", []))
    low = step.get("low")
    mid = step.get("mid")
    high = step.get("high")

    colors: list[str] = []
    for idx in range(len(arr)):
        if idx in swap:
            colors.append(COLOR_SWAP)
        elif idx in compare or idx == mid:
            colors.append(COLOR_COMPARE)
        elif idx in sorted_idx:
            colors.append(COLOR_SORTED)
        elif idx == low or idx == high:
            colors.append(COLOR_RANGE)
        else:
            colors.append(COLOR_DEFAULT)

    fig = go.Figure(
        data=[
            go.Bar(
                x=list(range(len(arr))),
                y=arr,
                marker_color=colors,
                text=arr,
                textposition="outside",
            )
        ]
    )
    fig.update_layout(
        xaxis_title="Index",
        yaxis_title="Value",
        height=380,
        margin=dict(l=20, r=20, t=30, b=20),
        showlegend=False,
    )
    return fig


def render_bars(step: dict[str, Any]) -> None:
    """Render the bar chart and step explanation in Streamlit."""
    fig = build_bars_figure(step)
    st.plotly_chart(fig, use_container_width=True)
    st.info(step.get("message", ""))
