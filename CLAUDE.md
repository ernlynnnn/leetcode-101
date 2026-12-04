# Repo instructions

- Do not add Co-Authored-By, Claude-Session, or any other AI attribution lines to commit messages or PR descriptions. Commit as the repo owner.
- **Never commit or push to `main`.** The owner commits everything on `main` from their own laptop so every commit is signed and shows as Verified. Commits made in the cloud are signed with a key that is not on the owner's account and show as unverified.
- Put each run's changes on the `drafts` branch instead: reset it to the latest `origin/main` first (`git fetch origin main && git checkout -B drafts origin/main`), commit there, then `git push --force origin drafts`. Force-pushing `drafts` is fine; it is only a staging area.
- In the run's notification, list the changed files and give the owner the command to copy them onto `main`: `git pull && git fetch origin drafts && git checkout origin/drafts -- <files>`, then commit and push.
- Set the git author before committing anything: `git config user.name ernlynnnn` and `git config user.email` set to the owner's GitHub email (the container defaults to `Claude <noreply@anthropic.com>`).
- Daily layout: `challenge/day-XXX/README.md` (problem, why, hints) and `challenge/day-XXX/solution.py`; log every day in the Progress table in the root `README.md`.
- Once the owner submits a solution, add a "Your solution vs optimal" section to that day's README: the optimal solution code plus time and space complexity for both the owner's solution and the optimal one.

## Picking problems

Each scheduled run picks the next question based on the Progress table and roadmap in `README.md` and the solutions committed in this repo. Adjust the level as solutions appear.

Current level: **Easy+ -> Medium** (owner found Days 1-2 too easy, 2026-11-29)

- From Day 3 on, assign approachable **Medium** problems: common interview staples, not Hard-adjacent.
- Never assign a basic Easy again; a tricky Easy is fine only as a warm-up for a brand-new topic.
- No Hard problems until the late roadmap (Days 66+).
