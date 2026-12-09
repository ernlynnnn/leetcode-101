# Day 12 - 454. 4Sum II (Medium)

Link: https://leetcode.com/problems/4sum-ii/

You get four integer arrays `nums1`, `nums2`, `nums3`, `nums4`, all of length `n`.
Return how many tuples `(i, j, k, l)` give

```
nums1[i] + nums2[j] + nums3[k] + nums4[l] == 0
```

Examples:
- `nums1 = [1,2], nums2 = [-2,-1], nums3 = [-1,2], nums4 = [0,2]` -> `2`
  - `(0,0,0,1)`: 1 + (-2) + (-1) + 2 = 0
  - `(1,1,0,0)`: 2 + (-1) + (-1) + 0 = 0
- `nums1 = [0], nums2 = [0], nums3 = [0], nums4 = [0]` -> `1`

Constraints: `1 <= n <= 200`, `-2^28 <= nums[i] <= 2^28`.

## Why this one
Days 6, 9 and 11 were all "running total + dict". They ended in O(n²) brute force,
so today is a short break from prefix sums, with the same core skill: **use a dict
to swap a nested loop for a lookup**. It's Two Sum (Day 1) with four arrays instead of one.

The brute force here is four nested loops, O(n⁴). With n = 200 that's 1.6 billion
steps, which won't pass. The goal is O(n²), and getting there is only one idea away.
Try to reach it yourself before you open Hint 2.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Four loops is O(n⁴). If you fix <code>a</code>, <code>b</code> and <code>c</code>, you need <code>d = -(a + b + c)</code> to be in <code>nums4</code>. A dict counting <code>nums4</code> makes that O(n³). Still too slow, but it's a step.</details>
<details><summary>Hint 2</summary>Split the four arrays into two pairs. <code>a + b + c + d == 0</code> is the same as <code>a + b == -(c + d)</code>.</details>
<details><summary>Hint 3</summary>Loop over every pair from <code>nums1</code> and <code>nums2</code> and count each sum <code>a + b</code> in a dict (use a <strong>count</strong>, because different pairs can give the same sum). That's n² pairs.</details>
<details><summary>Hint 4</summary>Then loop over every pair from <code>nums3</code> and <code>nums4</code>, and add <code>counts.get(-(c + d), 0)</code> to the answer. Same lookup as Day 6, where you counted earlier prefix sums.</details>

Goal: O(n²) time, O(n²) space, using two double loops and one dict of pair sums.
Save your solution as `solution.py` in this folder.
