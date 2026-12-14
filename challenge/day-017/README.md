# Day 17 - 15. 3Sum (Medium)

Link: https://leetcode.com/problems/3sum/

Given an integer array `nums`, return **all unique triplets** `[nums[i], nums[j], nums[k]]`
such that `i`, `j`, `k` are distinct and `nums[i] + nums[j] + nums[k] == 0`.

The answer must not contain duplicate triplets (order inside a triplet and order of
triplets don't matter).

Examples:
- `nums = [-1,0,1,2,-1,-4]` -> `[[-1,-1,2],[-1,0,1]]`
- `nums = [0,1,1]` -> `[]`
- `nums = [0,0,0]` -> `[[0,0,0]]`

Constraints: `3 <= nums.length <= 3000`, `-10^5 <= nums[i] <= 10^5`.

## Why this one
Third two-pointer problem and one of the most-asked interview questions. It is Day 15
(Two Sum II) wrapped in a loop: fix one number, then run the sorted two-pointer search
for the other two. The new skill is **skipping duplicates** cleanly so you never emit the
same triplet twice, without falling back to a set of tuples.

Brute force (three nested loops) is O(n³) and will TLE at `n = 3000`. Target O(n²).

Open backlog: Days 7, 12, 13, 14, 15 and 16. Day 15 is the direct building block for
today, so if you only clear one, clear that one first.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Sort <code>nums</code> first. Sorting is O(n log n), which is cheaper than the O(n²) loop that follows, and it makes both two pointers and duplicate-skipping possible.</details>
<details><summary>Hint 2</summary>Loop <code>i</code> over the array. For each <code>i</code>, you need two numbers in <code>nums[i+1:]</code> that sum to <code>-nums[i]</code>. That is exactly Day 15.</details>
<details><summary>Hint 3</summary>If <code>i &gt; 0</code> and <code>nums[i] == nums[i-1]</code>, skip it: you already found every triplet starting with that value. Bonus: if <code>nums[i] &gt; 0</code>, you can stop entirely.</details>
<details><summary>Hint 4</summary>After you find a match at <code>left</code>/<code>right</code>, record it, move both pointers inward, then keep moving <code>left</code> forward while <code>nums[left] == nums[left-1]</code> (and <code>left &lt; right</code>).</details>

Goal: O(n²) time, O(1) extra space besides the output (ignoring the sort).
Save your solution as `solution.py` in this folder.
