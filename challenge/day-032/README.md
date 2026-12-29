# Day 32 - 153. Find Minimum in Rotated Sorted Array (Medium)

Link: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

An array of **unique** integers was sorted in ascending order, then rotated between `1` and
`n` times (each rotation moves the last element to the front). Given the rotated array
`nums`, return its minimum element.
**You must write a solution in O(log n) time.**

Examples:
```
nums = [3,4,5,1,2]        -> 1    ([1,2,3,4,5] rotated 3 times)
nums = [4,5,6,7,0,1,2]    -> 0    ([0,1,2,4,5,6,7] rotated 4 times)
nums = [11,13,15,17]      -> 11   (rotated 4 times, so back to sorted)
```

Constraints: `1 <= n <= 5000`; `-5000 <= nums[i] <= 5000`; all values are unique.

## Why this one
Second day of the **binary search** block (Days 31-45). Yesterday you searched sorted data
for a known target. Today there is **no target**: you decide which half to keep by comparing
two elements of the array. That idea is the base for searching inside a rotated array.

`min(nums)` is O(n) and would probably pass, but it misses the point: target O(log n).

Open backlog: Days 7, 12-18, 20-31. No need to clear it all, and it is fine to start fresh
from today. If you have time for one extra, do Day 31 (Search a 2D Matrix) first: it is
plain binary search and a good warm-up for this one.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>A rotated array is two ascending pieces, and every number in the first piece is bigger than every number in the second. The minimum is where the second piece starts.</details>
<details><summary>Hint 2</summary>Look at <code>nums[mid]</code> and <code>nums[right]</code>. If <code>nums[mid] &gt; nums[right]</code>, which side of <code>mid</code> must the minimum be on?</details>
<details><summary>Hint 3</summary>If <code>nums[mid] &gt; nums[right]</code>, the minimum is strictly to the right: <code>left = mid + 1</code>. Otherwise <code>mid</code> itself could be the minimum, so keep it: <code>right = mid</code>, not <code>mid - 1</code>.</details>
<details><summary>Hint 4</summary>Loop <code>while left &lt; right</code> (not <code>&lt;=</code>, which would never end with <code>right = mid</code>). When the two meet, <code>nums[left]</code> is the answer. An array that is already sorted needs no special case.</details>

Goal: O(log n) time, O(1) extra space.
Save your solution as `solution.py` in this folder (LeetCode's template:
`class Solution:` with `def findMin(self, nums: List[int]) -> int:`).
