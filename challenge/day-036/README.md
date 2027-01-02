# Day 36 - 162. Find Peak Element (Medium)

Link: https://leetcode.com/problems/find-peak-element/

A **peak** is an element strictly greater than its neighbours. Given an integer array `nums`,
return the index of a peak. If there are several, any one of them is accepted. Treat the
positions just outside the array as minus infinity, so an end element only has to beat its
one neighbour.
**You must write a solution in O(log n) time.**

Examples:
```
nums = [1,2,3,1]         -> 2         (3 is a peak)
nums = [1,2,1,3,5,6,4]   -> 1 or 5    (2 and 6 are both peaks)
```

Constraints: `1 <= n <= 1000`; `-2^31 <= nums[i] <= 2^31 - 1`; `nums[i] != nums[i + 1]`.

## Why this one
Sixth day of the **binary search** block (Days 31-45). Until now something was always in
order: the array, its two halves, or the range of answers. Today the array is **not sorted
at all**, yet binary search still works, because one comparison tells you a half that must
contain a peak. The code is short; the reasoning is the exercise.

Scanning for the first drop is O(n) and would probably pass, but it misses the point:
target O(log n).

Open backlog: Days 7, 12-18, 20-35. No need to clear it all, and it is fine to start fresh
from today. If you have time for one extra, do Day 32 (Find Minimum in Rotated Sorted
Array): it has the same loop and also compares two elements instead of using a target.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Picture the array as hills. If you stand at <code>mid</code> and the next step goes up, what must exist somewhere on that side, given that the ground drops to minus infinity past the end?</details>
<details><summary>Hint 2</summary>Compare <code>nums[mid]</code> with <code>nums[mid + 1]</code>. They are never equal, so you are always going either up or down.</details>
<details><summary>Hint 3</summary>Going up: there is a peak strictly to the right, so <code>left = mid + 1</code>. Going down: <code>mid</code> itself may be the peak, so keep it with <code>right = mid</code>.</details>
<details><summary>Hint 4</summary>Start with <code>left, right = 0, len(nums) - 1</code> and loop <code>while left &lt; right</code>. Then <code>mid</code> is always less than <code>right</code>, so <code>mid + 1</code> is never out of range. Return <code>left</code>, the index, not the value.</details>

Goal: O(log n) time, O(1) extra space.
Save your solution as `solution.py` in this folder (LeetCode's template:
`class Solution:` with `def findPeakElement(self, nums: List[int]) -> int:`).
