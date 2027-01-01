# Day 35 - 34. Find First and Last Position of Element in Sorted Array (Medium)

Link: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/

Given an array of integers `nums` sorted in non-decreasing order (duplicates allowed) and an
integer `target`, return the first and last index of `target` as `[first, last]`. If `target`
is not in the array, return `[-1, -1]`.
**You must write a solution in O(log n) time.**

Examples:
```
nums = [5,7,7,8,8,10], target = 8   -> [3,4]
nums = [5,7,7,8,8,10], target = 6   -> [-1,-1]
nums = [], target = 0               -> [-1,-1]
```

Constraints: `0 <= n <= 10^5`; `-10^9 <= nums[i], target <= 10^9`; `nums` is sorted.

## Why this one
Fifth day of the **binary search** block (Days 31-45). Yesterday you looked for the first
speed that works. Today uses the same "find the first one" idea on a plain sorted array, so
it is a little gentler. Finding a boundary among duplicates is a common interview question.

Finding one match and then walking left and right is correct, but it becomes O(n) when many
values equal `target` (think `[8,8,8,8,8]`). Target O(log n).

Open backlog: Days 7, 12-18, 20-34. No need to clear it all, and it is fine to start fresh
from today. If you have time for one extra, do Day 34 (Koko Eating Bananas) after this one:
it uses the same loop.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Do two separate binary searches: one for the first position, one for the last. Neither stops early when it sees <code>target</code>.</details>
<details><summary>Hint 2</summary>Write a helper that returns the first index whose value is <code>&gt;= x</code>. What does it return for <code>x = target</code>?</details>
<details><summary>Hint 3</summary>These are integers, so the last <code>target</code> sits just before the first value <code>&gt;= target + 1</code>. The same helper gives you both ends.</details>
<details><summary>Hint 4</summary>Helper: <code>left, right = 0, len(nums)</code>; <code>while left &lt; right</code>; if <code>nums[mid] &gt;= x</code>, set <code>right = mid</code>, else <code>left = mid + 1</code>; return <code>left</code>. It can return <code>len(nums)</code>, so before using <code>first</code>, check that it is in range and that <code>nums[first] == target</code>; if not, return <code>[-1, -1]</code>.</details>

Goal: O(log n) time, O(1) extra space.
Save your solution as `solution.py` in this folder (LeetCode's template:
`class Solution:` with `def searchRange(self, nums: List[int], target: int) -> List[int]:`).
