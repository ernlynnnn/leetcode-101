# Day 11 - 523. Continuous Subarray Sum (Medium)

Link: https://leetcode.com/problems/continuous-subarray-sum/

Given an integer array `nums` and an integer `k`, return `True` if `nums` has a
**good subarray**, otherwise `False`.

A good subarray:
- has length **at least 2**, and
- its sum is a **multiple of `k`** (`0` counts as a multiple of `k`).

Examples:
- `nums = [23,2,4,6,7], k = 6` -> `True`  (`[2,4]` sums to 6)
- `nums = [23,2,6,4,7], k = 6` -> `True`  (the whole array sums to 42 = 7 * 6)
- `nums = [23,2,6,4,7], k = 13` -> `False`

Constraints: `1 <= nums.length <= 10^5`, `0 <= nums[i] <= 10^9`, `1 <= k <= 2^31 - 1`.

## Why this one
It's the sibling of Day 9 (Contiguous Array): **running sum + a dict of the first
index where each value appeared**. The one new idea is to store the running sum
**mod `k`** instead of the running sum itself. It's a very common interview
question, and it's the last prefix-sum problem before the roadmap moves to
two pointers and sliding window.

If Day 9's O(n) version still feels shaky, do Day 9 first (Hint 4 there). Today
is the same trick plus `% k`.

Watch out: subarrays of length 1 don't count, and `[0, 0]` is good for any `k`.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Brute force: for every start <code>i</code>, walk the end <code>j</code> from <code>i + 1</code>, keep a running total, and check <code>total % k == 0</code>. That's O(n²). It's correct but will time out at n = 10⁵.</details>
<details><summary>Hint 2</summary>The sum of <code>nums[i+1..j]</code> is <code>prefix[j] - prefix[i]</code>. That difference is a multiple of <code>k</code> exactly when <code>prefix[j] % k == prefix[i] % k</code>.</details>
<details><summary>Hint 3</summary>So keep a dict <code>{running % k: first index seen}</code>. When the current remainder is already in the dict, you've found a subarray whose sum is a multiple of <code>k</code>. Its length is <code>j - first_index</code>.</details>
<details><summary>Hint 4</summary>Start with <code>{0: -1}</code> (same as Day 9), so a good subarray starting at index 0 is found. Only store a remainder the <strong>first</strong> time you see it, and only return <code>True</code> when <code>j - first_index >= 2</code>.</details>

Goal: O(n) time, O(min(n, k)) space, one pass with a running remainder and a dict of first positions.
Save your solution as `solution.py` in this folder.
