# Algorithm Visualiser

An interactive educational web application built with **Python**, **Streamlit**, **Plotly**, and **Graphviz** to visualise Data Structure and OS CPU Scheduling algorithms step by step.

## Features

- **Step-by-step playback**: Play, Pause, Next, Previous, Reset, step slider, and adjustable speed.
- **Colour-coded visuals**: Consistent colour scheme across bar charts and Graphviz graphs (default blue, comparing/current yellow, swapping/active red, sorted/visited green, range/frontier purple).
- **Plain-English explanations**: Every step explains what is happening, alongside a complexity info box and a *How this algorithm works* expander.
- **Custom & random inputs**: Enter custom arrays, edge lists, or process tables, or generate random arrays.

## Supported Algorithms

| Category | Algorithms |
|---|---|
| **Sorting** | Bubble Sort |
| **Searching** | Linear Search, Binary Search |
| **Graphs** | BFS, DFS, Dijkstra |
| **Trees** | BST Inorder, Preorder, Postorder |
| **OS Scheduling** | FCFS, SJF (Non-preemptive), Priority (Non-preemptive), Round Robin |

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Run tests:

```bash
pytest
```

## Screenshots

- _Placeholder: Sorting & Searching bar chart view_
- _Placeholder: Graphviz BFS / Dijkstra view_
- _Placeholder: OS Scheduling Gantt chart & metrics table_
