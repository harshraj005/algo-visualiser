# Algorithm Visualiser

Step-by-step visualiser for Data Structure and OS algorithms, built with
Python + Streamlit.

## Algorithms (MVP)
- Sorting: Bubble, Selection, Insertion, Merge, Quick
- Searching: Linear, Binary
- Graphs: BFS, DFS, Dijkstra
- Trees: BST insert, Inorder / Preorder / Postorder
- OS Scheduling: FCFS, SJF, Priority, Round Robin

## Setup
```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Run tests
```
pytest
```

## Add a new algorithm
1. Write a pure function in `algorithms/` that returns a list of step dicts.
2. Add a renderer in `visuals/` if the existing ones do not fit.
3. Register it in `registry.py`.
4. Add tests in `tests/`.

## Live demo
_Add Streamlit Cloud URL here after deployment._
