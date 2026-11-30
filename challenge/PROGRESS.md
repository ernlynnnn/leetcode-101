# 101 Days of LeetCode

Started: 2026-11-28. Each scheduled run picks the next question based on this log
and the solutions committed in this repo. Level is adjusted as solutions appear.

Current level: **Easy+ → Medium** (owner found Days 1–2 too easy, 2026-11-29)

Difficulty rule from Day 3 on: pick **Medium** problems that are approachable (common
interview staples, not Hard-adjacent). Never assign a basic Easy again; a tricky Easy is
fine only as a warm-up for a brand-new topic.

| Day | Date | Problem | Difficulty | Topic | Status |
|-----|------|---------|------------|-------|--------|
| 1 | 2026-11-28 | [1. Two Sum](https://leetcode.com/problems/two-sum/) | Easy | Arrays, Hash Map | Solved (brute force O(n²)); O(n) hash map pending |
| 2 | 2026-11-29 | [217. Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Arrays, Hash Set | Solved (hash set, O(n)) |
| 3 | 2026-11-30 | [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | Hashing, Strings | Solved (sorted key + list lookup, O(n²·k) worst); optimal uses a dict, O(n·k log k) |

## Roadmap (rough, adapts to progress)
- Days 3–15: Arrays & hashing, prefix sums (Medium) — e.g. Group Anagrams, Top K Frequent Elements, Product of Array Except Self, Longest Consecutive Sequence, Subarray Sum Equals K
- Days 16–30: Two pointers, sliding window, stack (Medium)
- Days 31–45: Binary search, linked lists (Medium)
- Days 46–65: Trees, BFS/DFS, recursion (Medium)
- Days 66–80: Heaps, backtracking, graphs (Medium, occasional easier Hard)
- Days 81–101: Dynamic programming, greedy, mixed review (Medium → some Hard)

How to submit: put your solution at `challenge/day-XXX/solution.<ext>` and commit.
