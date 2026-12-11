# Review and testing checklist (do this after EVERY AI change)

1. Read the diff. If you do not understand a function, ask the AI to explain it now.
2. Run `pytest`.
3. Run the app and try three inputs: normal, edge (empty, one item, duplicates), bad (letters, blank).
4. Check that highlighted bars/nodes match the explanation text.
5. Commit.

## Bugs AI commonly introduces here (look for them on purpose)
- All steps showing the final array because lists were stored by reference, not copied.
- Off-by-one errors in binary search and merge / quick sort ranges.
- SJF or Round Robin ignoring CPU idle time before the first arrival.
- Round Robin putting a newly arrived process in the wrong queue position.
- Dijkstra crashing on unreachable nodes or negative weights.
- Streamlit reruns resetting the step counter because state is not in st.session_state.

## Viva preparation
Be ready to explain: the step schema, why algorithms are pure functions, how one
algorithm becomes frames, and the complexity of each algorithm. At the end ask
the AI to quiz you on your own code.
