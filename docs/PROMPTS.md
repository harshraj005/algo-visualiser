# Build prompts (paste one at a time, in order)

Rule: finish, test and commit each prompt before pasting the next.
Always start a new session with:
"Read CLAUDE.md, docs/PRD.md and docs/PROGRESS.md, then wait for my task."

---
## M0: Setup check
```
Check that the folder structure matches docs/PRD.md section 11. Create a
minimal app.py that shows a title and a sidebar with the five category names.
Do not add anything else. Tell me how to run it and how to run pytest.
```

## M1: Skeleton and step player
```
Build ui/player.py: given a list of steps and a render function, show Prev,
Play/Pause, Next, Reset, a step slider and a speed slider. Keep the current
step in st.session_state. Playback loops with an st.empty() placeholder and
time.sleep; clicking any widget naturally pauses it. Add registry.py and a
dummy algorithm returning 10 fake steps so I can test the player. Wire app.py
with the sidebar category and algorithm selectors. Give me a plan first.
```

## M2: Sorting
```
Implement Bubble Sort in algorithms/sorting.py returning steps in the PRD
schema. Add visuals/bars.py to draw one step as a Plotly bar chart using the
colour convention. Add tests/test_sorting.py. Wire it into the registry. Add an
input box (comma separated numbers) and a Random button with a size slider.
Stop and let me test before doing anything else.
```
```
Following the same pattern, add Selection Sort and Insertion Sort with tests.
```
```
Add Merge Sort and Quick Sort. For merge sort, show the merge step by step
inside the original array positions. Add tests.
```

## M3: Searching
```
Add Linear Search and Binary Search in algorithms/searching.py. Binary search
needs sorted input: auto-sort and say so in the step message. Highlight low,
mid, high using the colour convention. Add a target input. Add tests including
target not found and empty list.
```

## M4: Graphs and trees
```
Add visuals/graph_view.py that turns a graph and a step into a Graphviz DOT
string (current node yellow, visited nodes green). Add algorithms/graphs.py
with BFS and DFS. Input is an edge-list text box like "A-B, A-C, B-D" plus a
start node. Add tests.
```
```
Add Dijkstra with weighted edges like "A-B:4". Show the distance table in each
step. Handle unreachable nodes and reject negative weights. Add tests.
```
```
Add a BST in algorithms/trees.py: insert a list of numbers, then show Inorder,
Preorder and Postorder traversal step by step. Draw with Graphviz. Add tests.
```

## M5: OS scheduling
```
Add algorithms/scheduling.py with FCFS and SJF (non-preemptive). Input is a
table of processes with arrival and burst time. Return the gantt list, result
table, averages and per-time steps with the ready queue, as in the PRD. Handle
idle CPU gaps. Add visuals/gantt.py and tests with hand-calculated expected
values that I can verify.
```
```
Add Priority (non-preemptive, lower number = higher priority) and Round Robin
with a quantum input. Be careful with processes that arrive while another is
running. Add tests.
```

## M6: Polish
```
Add input validation everywhere using the limits in the PRD, a complexity info
box for every algorithm, and a short "how this algorithm works" expander.
Update README.md with features and screenshots placeholders.
```

## M7: Deploy
```
Check that requirements.txt is complete for Streamlit Community Cloud and that
no secrets are committed. Then list the exact deployment steps for
share.streamlit.io.
```

## Stretch (only if time remains)
```
Add Page Replacement (FIFO, LRU) as a new category following the same
pattern. Plan first.
```

## Anytime: viva prep
```
Quiz me on this codebase like a viva examiner. Ask one question at a time and
tell me if my answer is right.
```
