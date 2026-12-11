# Project rules: Algorithm Visualiser

## Project
Educational web app that visualises Data Structure and OS scheduling algorithms
step by step. Stack: Python 3.11, Streamlit, Plotly, Graphviz DOT
(st.graphviz_chart), pytest. No database. No external APIs.

Start of every session: read docs/PRD.md and docs/PROGRESS.md.
End of every milestone: update docs/PROGRESS.md.

## Architecture (do not deviate)
- algorithms/*.py : pure functions. NO Streamlit imports. Each returns a list of
  step dicts using the schema in docs/PRD.md.
- visuals/*.py    : take one step, return a Plotly figure or a DOT string.
- ui/player.py    : playback controls (prev/play/next/reset/speed) using
  st.session_state.
- registry.py     : maps category -> algorithm name -> function, info, renderer.
- app.py          : wiring only, under 100 lines.
- tests/          : one test file per algorithm module.

## Working rules
1. Do one task at a time. Do not touch unrelated files or refactor things I did
   not ask about.
2. For anything bigger than a single function, give a short plan first and wait
   for my OK.
3. Do not add new dependencies without asking.
4. Every algorithm needs pytest tests: normal input, empty, single element,
   duplicates, already sorted / reversed where relevant.
5. Step snapshots must be copies (list(arr)), never references.
6. Keep code simple and readable. I must be able to explain it in a viva. Use
   type hints, a one-line docstring per function, and comments that explain why,
   not what.
7. Never change the step dict schema without asking.
8. Invalid user input shows st.error(...) and never crashes the app.
9. No hardcoded secrets, no network calls, no telemetry.
10. Do not delete files or edit requirements.txt without telling me.
11. After every change: run pytest, then tell me what you ran and the result.
    Never say something works without running it.
12. Commit messages use prefixes: feat:, fix:, test:, docs:, chore:
    (suggest the message, I will run git commit myself unless I say otherwise).

## Colour convention (use everywhere)
- default                      #4C78A8 (blue)
- comparing / current          #F4C430 (yellow)
- swapping / active            #E4572E (red)
- sorted / visited / done      #3BB273 (green)
- low / high range markers     #9B59B6 (purple)
