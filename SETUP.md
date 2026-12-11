# Quick start (do this once, in order)

1. Copy this whole folder to where you keep projects and open a terminal in it.
2. Create the virtual environment and install packages:
   ```
   python -m venv .venv
   source .venv/bin/activate          # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Git + GitHub:
   ```
   git init -b main
   git add .
   git commit -m "chore: initial project setup"
   ```
   Create an EMPTY repo on github.com (no README), then:
   ```
   git remote add origin https://github.com/<your-username>/algo-visualiser.git
   git push -u origin main
   ```
4. Start your AI agent in this folder (Claude Code reads CLAUDE.md, Codex reads AGENTS.md).
5. Open docs/PROMPTS.md and paste the prompts one at a time, testing and committing after each.
6. Follow docs/TESTING_CHECKLIST.md after every change.

Notes
- No database and no API keys are needed.
- .env and .streamlit/secrets.toml are gitignored. Run `git status` before every push.
