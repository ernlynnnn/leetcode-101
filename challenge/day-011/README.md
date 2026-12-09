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

## Your solution vs optimal

n = length of `nums`.

| | Approach | Time | Space |
|---|---|---|---|
| **Your solution** | For every start `i`, walk `j` from `i + 1` with a running total and check `total % k == 0` | **O(n²)** | **O(1)** |
| **Optimal** | One pass with a running remainder `% k` and a dict of the first index where each remainder appeared | **O(n)** | O(min(n, k)) |

Your brute force is correct. It matches the optimal answer on 3,000 random tests,
including zeros. Starting `j` at `i + 1` handles the "length at least 2" rule neatly.

The problem is speed. n can be 10⁵. Locally n = 2·10⁴ with no good subarray took
~17 s against ~0.015 s for the optimal at n = 10⁵, so expect **Time Limit Exceeded**.

### Optimal solution (Python)
```python
class Solution(object):
    def checkSubarraySum(self, nums, k):
        first = {0: -1}     # remainder -> first index seen; -1 covers subarrays starting at 0
        rem = 0

        for j, x in enumerate(nums):
            rem = (rem + x) % k
            if rem in first:
                if j - first[rem] >= 2:     # length check
                    return True
            else:
                first[rem] = j              # store only the FIRST index

        return False
```

**Why it works.** If the running sum has the same remainder mod `k` at index `i` and at
index `j`, then the numbers between them add up to a multiple of `k`. Keeping the first
index makes the gap as long as possible, so the length-2 check is fair.

Trace with `nums = [23, 2, 4, 6, 7], k = 6`:

| j | x | rem | first after | result |
|---|---|---|---|---|
| — | — | 0 | `{0:-1}` | |
| 0 | 23 | 5 | `{0:-1, 5:0}` | |
| 1 | 2 | 1 | `{…, 1:1}` | |
| 2 | 4 | 5 | unchanged | 5 seen at 0, length 2 -> **True** (`[2, 4]`) |

**Takeaway:** Days 6, 9 and 11 are one pattern: a running total, a dict of earlier
totals, and a lookup. What changes is what you store (count vs first index) and what
you compare (`running - k`, the balance itself, or `running % k`). Three days in a row
ended in O(n²) brute force, so before moving on, try re-writing one of them in O(n)
without looking.
