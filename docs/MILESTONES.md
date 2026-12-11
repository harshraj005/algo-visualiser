# Milestones (24-hour plan)

| # | Milestone | Hours | Done when |
|---|---|---|---|
| M0 | Setup | 0:00-1:00 | Repo created, venv ready, rules file in place, hello-world Streamlit page runs, first commit pushed |
| M1 | Skeleton + step player | 1:00-3:00 | Sidebar, registry, play/pause/next/prev/speed work with one dummy algorithm |
| M2 | Sorting | 3:00-6:00 | 5 sorts with coloured bars, explanations, tests passing |
| M3 | Searching | 6:00-7:30 | Linear and Binary with low/mid/high markers |
| M4 | Graphs + trees | 7:30-11:30 | BFS, DFS, Dijkstra, BST traversals drawn with Graphviz |
| M5 | OS scheduling | 11:30-15:30 | 4 algorithms, Gantt chart, metrics table, tests passing |
| M6 | Polish + tests | 15:30-19:00 | Input validation, complexity boxes, README with screenshots |
| M7 | Deploy + demo | 19:00-22:00 | Live URL, demo script, report/PPT draft |
| Buffer | Fixes + sleep | 22:00-24:00 | Bug fixes only, nothing new |

## Cut line if behind schedule
- At 11:30: drop Dijkstra and trees.
- At 15:30: drop Priority scheduling.
- Never cut tests or the README.

## Git habit
Commit after every working step. Tag each milestone, e.g. `git tag m2-sorting`.
Undo uncommitted AI damage: `git restore .`  Undo a bad commit: `git revert HEAD`.
