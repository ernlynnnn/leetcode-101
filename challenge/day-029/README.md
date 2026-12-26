# Day 29 - 1004. Max Consecutive Ones III (Medium)

Link: https://leetcode.com/problems/max-consecutive-ones-iii/

Given a binary array `nums` and an integer `k`, return the length of the longest run of
consecutive `1`s you can get if you may flip **at most** `k` zeros to ones.

Examples:
```
nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2   -> 6   (flip the zeros at indices 5 and 10)
nums = [0,0,1,1,0,0,1], k = 0           -> 2   (no flips allowed)
nums = [0,0,0], k = 5                   -> 3   (more flips than zeros is fine)
```

Constraints: `1 <= nums.length <= 10^5`; each `nums[i]` is `0` or `1`; `0 <= k <= nums.length`.

## Why this one
Still in the **two pointers / sliding window / stack** block (Days 15-30). This is a
variable-size window that only has to track **one number**, so there is no dict and no
26-slot list. The trick is to reword the question until it becomes a window question.

Checking every start and end is O(n²), like your first versions of Days 6, 9 and 11, and will
likely TLE at `n = 10^5`. Target O(n).

Open backlog: Days 7, 12-18, 20-28. No need to clear it all: if you have time for one extra,
do Day 20 (Longest Repeating Character Replacement). It is the same idea with 26 letters
instead of two values, so it should feel much easier right after this one.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>You never need to actually flip anything. What must be true about a subarray for it to become all ones with at most <code>k</code> flips?</details>
<details><summary>Hint 2</summary>It must contain at most <code>k</code> zeros. So the question is really: what is the longest subarray with at most <code>k</code> zeros?</details>
<details><summary>Hint 3</summary>Keep a window <code>[left, right]</code> and a count <code>zeros</code>. Move <code>right</code> one step at a time. When the window has too many zeros, which end do you move, and until when?</details>
<details><summary>Hint 4</summary><code>while zeros &gt; k</code>: if <code>nums[left] == 0</code>, do <code>zeros -= 1</code>; then <code>left += 1</code>. After the loop the window is valid, so <code>best = max(best, right - left + 1)</code>. Each pointer only moves forward, so it's O(n) overall.</details>

Goal: O(n) time, O(1) extra space.
Save your solution as `solution.py` in this folder (LeetCode's template:
`class Solution:` with `def longestOnes(self, nums: List[int], k: int) -> int:`).
