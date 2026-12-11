"""Plotly Gantt chart and metrics renderer for OS scheduling results."""

from typing import Any

import plotly.graph_objects as go
import streamlit as st

COLOR_IDLE = "#BDC3C7"
COLOR_RUNNING = "#4C78A8"


def build_gantt_figure(gantt: list[tuple[str, int, int]]) -> go.Figure:
    """Build a Plotly horizontal bar Gantt chart from (pid, start, end) tuples."""
    fig = go.Figure()
    for pid, start, end in gantt:
        color = COLOR_IDLE if pid == "IDLE" else COLOR_RUNNING
        fig.add_trace(
            go.Bar(
                x=[end - start],
                y=[pid],
                base=[start],
                orientation="h",
                marker_color=color,
                text=f"{pid} ({start}–{end})",
                textposition="inside",
                hovertemplate=f"{pid}: {start} to {end} (duration {end - start})<extra></extra>",
                showlegend=False,
            )
        )
    fig.update_layout(
        xaxis_title="Time",
        yaxis_title="Process",
        barmode="stack",
        height=320,
        margin=dict(l=20, r=20, t=20, b=20),
    )
    return fig


def render_scheduling(result: dict[str, Any]) -> None:
    """Render the Gantt chart, process metrics table, averages, and step log."""
    gantt = result.get("gantt", [])
    if not gantt:
        st.info("No processes to schedule.")
        return

    st.plotly_chart(build_gantt_figure(gantt), use_container_width=True)

    col1, col2 = st.columns(2)
    col1.metric("Average Waiting Time", f"{result['avg_wt']}")
    col2.metric("Average Turnaround Time", f"{result['avg_tat']}")

    st.subheader("Process Metrics")
    st.table(result["table"])

    st.subheader("Execution Steps")
    for step in result.get("steps", []):
        st.write(f"- {step['message']} | Ready queue: {step['ready_queue']}")
