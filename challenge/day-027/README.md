# Day 27 - 209. Minimum Size Subarray Sum (Medium)

Link: https://leetcode.com/problems/minimum-size-subarray-sum/

Given an array of **positive** integers `nums` and a positive integer `target`, return the
length of the **shortest** contiguous subarray whose sum is greater than or equal to
`target`. If there is no such subarray, return `0`.

Examples:
```
target = 7,  nums = [2,3,1,2,4,3]      -> 2   ([4,3])
target = 4,  nums = [1,4,4]            -> 1   ([4])
target = 11, nums = [1,1,1,1,1,1,1,1]  -> 0   (total is only 8)
```

Constraints: `1 <= target <= 10^9`; `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^4`.

## Why this one
After six stack days, this goes back to **sliding window** (Days 15-30: two pointers,
sliding window, stack). Your Day 19 window had a fixed size; here the window grows and
shrinks, and it only tracks one number, so it is a gentle way into variable-size windows.

It also looks like Days 6, 9 and 11, where your running-sum double loop was O(n²). That
version works here too but will likely TLE at `n = 10^5`. Because every number is positive,
you can reach O(n) without a dict.

Open backlog: Days 7, 12-18, 20-26. No need to clear it all: if you have time for one extra,
do Day 18 (Longest Substring Without Repeating Characters), which uses the same
grow-and-shrink window.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>All numbers are positive. What always happens to the sum when you add an element on the right? When you remove one from the left?</details>
<details><summary>Hint 2</summary>Keep a window <code>[left, right]</code> and its running <code>total</code>. Move <code>right</code> one step at a time, adding <code>nums[right]</code>.</details>
<details><summary>Hint 3</summary>As soon as <code>total &gt;= target</code>, the window is valid. Record its length, then try to make it shorter from the left. Should that be an <code>if</code> or a <code>while</code>?</details>
<details><summary>Hint 4</summary><code>while total &gt;= target</code>: <code>best = min(best, right - left + 1)</code>, <code>total -= nums[left]</code>, <code>left += 1</code>. Start with <code>best = float('inf')</code> and return 0 if it never changed. Each pointer only moves forward, so it's O(n) overall.</details>

Goal: O(n) time, O(1) extra space.
Save your solution as `solution.py` in this folder (LeetCode's template:
`class Solution:` with `def minSubArrayLen(self, target: int, nums: List[int]) -> int:`).
