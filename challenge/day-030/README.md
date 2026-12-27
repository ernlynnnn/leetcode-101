# Day 30 - 713. Subarray Product Less Than K (Medium)

Link: https://leetcode.com/problems/subarray-product-less-than-k/

Given an array of positive integers `nums` and an integer `k`, return the **number** of
contiguous subarrays whose product is **strictly less than** `k`.

Examples:
```
nums = [10,5,2,6], k = 100  -> 8   ([10], [5], [2], [6], [10,5], [5,2], [2,6], [5,2,6])
nums = [1,1,1],    k = 2    -> 6   (every subarray has product 1)
nums = [1,2,3],    k = 0    -> 0   (no product is below 0)
```

Constraints: `1 <= nums.length <= 3 * 10^4`; `1 <= nums[i] <= 1000`; `0 <= k <= 10^6`.

## Why this one
This closes the **two pointers / sliding window / stack** block (Days 15-30). The window
moves just like Day 29's, but instead of the *longest* valid window you **count all** valid
subarrays. That one counting step is the new idea today.

Extending a running product from every start is O(n²), like your first version of Day 6, and
will likely TLE. Target O(n).

Open backlog: Days 7, 12-18, 20-29. No need to clear it all: if you have time for one extra,
do Day 18 (Longest Substring Without Repeating Characters), the most commonly asked
sliding-window question of the block. Binary search starts tomorrow.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>All numbers are at least 1. So what happens to the product when the window grows? When it shrinks? That is why a sliding window works here.</details>
<details><summary>Hint 2</summary>Keep a window <code>[left, right]</code> and its <code>product</code>. Multiply by <code>nums[right]</code>; while the product is too big, divide by <code>nums[left]</code> (use <code>//=</code>) and move <code>left</code>.</details>
<details><summary>Hint 3</summary>Once the window is valid, how many valid subarrays end exactly at <code>right</code>? They can start at <code>left</code>, <code>left + 1</code>, ..., <code>right</code>.</details>
<details><summary>Hint 4</summary>That is <code>right - left + 1</code> new subarrays: add it to the answer at every step. Watch the edge case <code>k &lt;= 1</code>: no product can be below 1, so return 0 up front, or the shrinking loop will run past the window.</details>

Goal: O(n) time, O(1) extra space.
Save your solution as `solution.py` in this folder (LeetCode's template:
`class Solution:` with `def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:`).
