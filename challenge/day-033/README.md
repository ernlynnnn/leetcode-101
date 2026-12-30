# Day 33 - 33. Search in Rotated Sorted Array (Medium)

Link: https://leetcode.com/problems/search-in-rotated-sorted-array/

An array of **unique** integers was sorted in ascending order, then possibly rotated at an
unknown position. Given the rotated array `nums` and an integer `target`, return the index
of `target`, or `-1` if it is not there.
**You must write a solution in O(log n) time.**

Examples:
```
nums = [4,5,6,7,0,1,2], target = 0   -> 4
nums = [4,5,6,7,0,1,2], target = 3   -> -1
nums = [1], target = 0               -> -1
```

Constraints: `1 <= n <= 5000`; `-10^4 <= nums[i], target <= 10^4`; all values are unique.

## Why this one
Third day of the **binary search** block (Days 31-45), and a very common interview question.
It joins the last two days: Day 31's search for a target, on Day 32's rotated array. The new
step is working out which half is sorted, then using that half to decide where to go.

`nums.index(target)` is O(n) and would probably pass, but it misses the point: target O(log n).

Open backlog: Days 7, 12-18, 20-32. No need to clear it all, and it is fine to start fresh
from today. If you have time for one extra, do Day 32 (Find Minimum in Rotated Sorted Array)
first: it is shorter and uses the same picture of the array.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Cut a rotated array at any <code>mid</code>. At least one of the two halves is always in normal sorted order. How can you tell which one by comparing two elements?</details>
<details><summary>Hint 2</summary>If <code>nums[left] &lt;= nums[mid]</code>, the left half is sorted. Otherwise the right half is sorted.</details>
<details><summary>Hint 3</summary>In a sorted half, its two end values tell you right away whether <code>target</code> can be inside. If it can, search that half. If not, search the other one.</details>
<details><summary>Hint 4</summary>Loop <code>while left &lt;= right</code> and return <code>mid</code> on a match. Left half sorted: if <code>nums[left] &lt;= target &lt; nums[mid]</code>, set <code>right = mid - 1</code>, else <code>left = mid + 1</code>. Right half sorted: if <code>nums[mid] &lt; target &lt;= nums[right]</code>, set <code>left = mid + 1</code>, else <code>right = mid - 1</code>. The <code>&lt;=</code> in Hint 2 matters when <code>left == mid</code>.</details>

Goal: O(log n) time, O(1) extra space.
Save your solution as `solution.py` in this folder (LeetCode's template:
`class Solution:` with `def search(self, nums: List[int], target: int) -> int:`).
