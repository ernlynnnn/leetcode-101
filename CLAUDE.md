# Repo instructions

- Commit as the repo owner, that is, "ernlynnnn"
- Do not commit Claude as author or co-author to Claude-Session, or any other AI attribution lines to commit messages or PR descriptions. 
- Commit and push directly to `main`. Do not create a new branch per day - the owner tests solutions on LeetCode first.
- Daily layout: `challenge/day-XXX/README.md` (problem, why, hints) and `challenge/day-XXX/solution.py`; log every day in the Progress table in the root `README.md`.
- Once the owner submits a solution, add a "Your solution vs optimal" section to that day's README: the optimal solution code plus time and space complexity for both the owner's solution and the optimal one.

## Picking problems

Each scheduled run picks the next question based on the Progress table and roadmap in `README.md` and the solutions committed in this repo. Adjust the level as solutions appear.

Current level: **Easy+ -> Medium** (owner found Days 1-2 too easy, 2026-11-29)

- From Day 3 on, assign approachable **Medium** problems: common interview staples, not Hard-adjacent.
- Never assign a basic Easy again; a tricky Easy is fine only as a warm-up for a brand-new topic.
- No Hard problems until the late roadmap (Days 66+).
