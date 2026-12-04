# Day 7 — 128. Longest Consecutive Sequence (Medium)

Link: https://leetcode.com/problems/longest-consecutive-sequence/

Given an unsorted array of integers `nums`, return the **length of the longest
consecutive elements sequence** (numbers that follow each other: `x, x+1, x+2, ...`).
The numbers do not need to be next to each other in the array.

You must write an algorithm that runs in **O(n)** time.

Examples:
- `nums = [100,4,200,1,3,2]` → `4`  (the sequence `[1,2,3,4]`)
- `nums = [0,3,7,2,5,8,4,6,0,1]` → `9`  (`0` through `8`)
- `nums = [1,0,1,2]` → `3`  (duplicates don't extend a run)

Constraints: `0 <= nums.length <= 10^5`, `-10^9 <= nums[i] <= 10^9`.

## Why this one
It's the last "arrays & hashing" staple from the roadmap, and it goes back to the
**hash set** from Day 2, this time used for fast lookups instead of just spotting
duplicates. The problem says O(n) up front, so sorting (O(n log n)) is not
the intended answer. That gives you practice on the step you've been missing on
Days 5-6: going from "it works" to "it's fast enough".

Watch out: the input can be **empty** (answer `0`) and can contain **duplicates**.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>A simple version that works: sort the array, then walk through it counting how long each run of <code>+1</code> steps is (skip equal neighbours). That's O(n log n). It's fine as a first pass, but try for O(n) after.</details>
<details><summary>Hint 2</summary>Put every number in a <code>set</code>. Now "is <code>x + 1</code> in the array?" is an O(1) question.</details>
<details><summary>Hint 3</summary>If you start counting upward from <em>every</em> number, a run like 1,2,3,4 gets walked from 1, then from 2, then from 3... that's O(n²) in the worst case. Only start counting from a number that is the <strong>start</strong> of a run.</details>
<details><summary>Hint 4</summary><code>x</code> is the start of a run exactly when <code>x - 1</code> is <strong>not</strong> in the set. From each start, count up while <code>x + 1</code> is in the set. Each number is then visited at most twice, so the total is O(n). Loop over the <em>set</em>, not <code>nums</code>, so duplicates don't repeat work.</details>

Goal: O(n) time, O(n) space, using a hash set and counting only from run starts.
Save your solution as `solution.py` in this folder.
