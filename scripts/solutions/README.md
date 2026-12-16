# Solutions tooling (dev only)

Helpers used to write and check the Python solutions tracks. Run them from the project root. Full workflow, file format and lessons learned: [docs/SOLUTIONS-HANDOFF.md](../../docs/SOLUTIONS-HANDOFF.md).

| Tool | What it does |
|---|---|
| `extract.py <topic>/problems.md 1-25` | Prints a compact digest of the problems (statement, example, starter code). Descriptions are cut short: read the full text before coding an ambiguous problem. |
| `reg.py <track dir> <file> "<title>" <topic dir> <topic number> "<topic name>"` | Registers a solutions file in `curriculum.json` and adds its row to the track README. |
| `diff_run.js <topic dir> <out.json>` | Runs the JavaScript reference solutions of a topic, recording every top-level call and result as JSON (the files get big: keep them in a temp folder, never commit them). |
| `replay.py <python file> <calls.json> [-v]` | Replays those recorded calls on the Python solutions and reports mismatches. |
| `drafts/` | Unfinished solution files (suffix `.txt` so nothing runs them). |
