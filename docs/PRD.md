# Product Requirements Document: Algorithm Visualiser

## 1. What the app does
A web app where a student picks an algorithm, enters or randomises the input,
and watches it run step by step with colour-coded visuals and a plain-English
explanation of every step. Covers Data Structures (sorting, searching, graphs,
trees) and Operating Systems (CPU scheduling).

## 2. Who it is for
- Primary: 1st to 3rd year CS students revising for exams and viva.
- Secondary: teacher / examiner watching a live demo.

## 3. Problem
Algorithms are taught with static textbook diagrams, so students cannot see how
state changes at each step. This tool makes every step visible and controllable
(play, pause, step forward, step back, change speed).

## 4. MVP scope

| Category | Algorithms (must have) |
|---|---|
| Sorting | Bubble, Selection, Insertion, Merge, Quick |
| Searching | Linear, Binary |
| Graphs | BFS, DFS, Dijkstra |
| Trees | BST insert, Inorder / Preorder / Postorder traversal |
| OS Scheduling | FCFS, SJF (non-preemptive), Priority (non-preemptive), Round Robin |

Common controls for every algorithm: Play/Pause, Next, Previous, Reset, speed
slider, custom input or Random, step counter, explanation text for the current
step, info box with time and space complexity.

Scheduling extras: editable process table, Gantt chart, waiting time and
turnaround time per process, averages.

### Out of scope for v1 (stretch only if hours remain)
User accounts, database, saved sessions, SRTF, page replacement (FIFO/LRU),
deadlock / Banker's algorithm, mobile layout, side-by-side race mode.

## 5. User flow
1. Open the app.
2. Pick a category in the sidebar.
3. Pick an algorithm.
4. Type an input or click Random.
5. Click Run.
6. Play, or step through manually.
7. Read the explanation and complexity info.
8. Change the input and repeat.

## 6. Core design idea
Every algorithm is a pure Python function that returns a list of steps
(frames). The UI only draws frame number N. Adding a new algorithm means adding
one function plus one registry entry.

## 7. Technologies and purpose

| Layer | Tool | Purpose |
|---|---|---|
| Language | Python 3.11+ | All algorithm and UI logic |
| UI | Streamlit | Sidebar, buttons, sliders, layout, no JS needed |
| Bar charts, Gantt | Plotly | Per-bar colours, Gantt with hover |
| Graph / tree drawing | Graphviz DOT via st.graphviz_chart | Nodes and edges with highlight colours, no system install |
| Playback state | st.session_state | Current step and play state across reruns |
| Tests | pytest | Correctness and edge cases |
| Version control | Git + GitHub | Revert bad AI edits |
| Hosting | Streamlit Community Cloud | Free public demo from GitHub |

No database. No API keys.

## 8. Data model (in-memory step schemas, do not change without asking)

### Sorting / searching step
```python
{
  "array": [5, 3, 8, 1],
  "compare": [0, 1],      # indices being compared
  "swap": [],             # indices being swapped
  "sorted": [3],          # indices in final position
  "low": None, "mid": None, "high": None,   # binary search markers
  "message": "Compare 5 and 3: 5 > 3, so swap them."
}
```

### Graph / tree step
```python
{
  "current": "B",
  "visited": ["A"],
  "frontier": ["C", "D"],       # queue / stack contents
  "dist": {"A": 0, "B": 4},     # Dijkstra only
  "message": "Visit B, add its neighbours to the queue."
}
```

### Scheduling result
```python
{
  "gantt": [("P1", 0, 2), ("P2", 2, 5)],   # (pid, start, end), idle shown as ("IDLE", s, e)
  "table": [{"pid": "P1", "arrival": 0, "burst": 5,
             "completion": 9, "tat": 9, "wt": 4}],
  "avg_wt": 4.2,
  "avg_tat": 8.1,
  "steps": [{"time": 2, "running": "P1", "ready_queue": ["P2"], "message": "..."}]
}
```

## 9. Non-functional requirements
- Runs with one command: `streamlit run app.py`
- Limits: arrays up to 30 elements, graphs up to 10 nodes, up to 10 processes.
- Bad input shows a friendly error, never a crash.
- Same colour meaning everywhere (see CLAUDE.md).

## 10. Success criteria
- Every MVP algorithm runs and passes pytest.
- Live demo works on laptop and on the public URL.
- Student can explain any file in the repo in a viva.

## 11. Folder structure
```
algo-visualiser/
  app.py                  wiring only
  registry.py
  algorithms/  sorting.py searching.py graphs.py trees.py scheduling.py
  visuals/     bars.py graph_view.py gantt.py
  ui/          player.py
  tests/
  docs/        PRD.md WIREFRAMES.md MILESTONES.md PROMPTS.md TESTING_CHECKLIST.md PROGRESS.md
  CLAUDE.md  AGENTS.md  README.md  requirements.txt  .gitignore
```
