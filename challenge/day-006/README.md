# Day 6 — 560. Subarray Sum Equals K (Medium)

Link: https://leetcode.com/problems/subarray-sum-equals-k/

Given an array of integers `nums` and an integer `k`, return the **total number
of subarrays** whose sum equals `k`.

A subarray is a contiguous, non-empty sequence of elements within an array.

Examples:
- `nums = [1,1,1], k = 2` → `2`
- `nums = [1,2,3], k = 3` → `2`  (`[1,2]` and `[3]`)

Constraints: `1 <= nums.length <= 2 * 10^4`, `-1000 <= nums[i] <= 1000`,
`-10^7 <= k <= 10^7`.

## Why this one
Day 5's takeaway was "keep a running total instead of recomputing everything
before `i`". This problem uses that same idea with **sums** (a *prefix sum*), and
then joins it with the dict skills from Days 3-4. It's one of the most common
interview Mediums, and the "prefix sum + hash map" pattern comes back a lot.

Watch out: `nums` can contain **negative numbers**, so a sliding window does
not work here. Don't go down that path.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Brute force: for every start <code>i</code>, extend the end <code>j</code> and keep a running sum (don't re-add the whole slice each time, that's the Day 5 trap). That's O(n²). It's correct, but with n = 2·10⁴ in Python it will probably time out. Get it working first anyway.</details>
<details><summary>Hint 2</summary>Let <code>prefix</code> = the sum of everything from index 0 up to the current index. The sum of the subarray <code>nums[i+1..j]</code> is <code>prefix[j] - prefix[i]</code>.</details>
<details><summary>Hint 3</summary>You want <code>prefix[j] - prefix[i] == k</code>, which means <code>prefix[i] == prefix[j] - k</code>. So at each <code>j</code>, ask: "how many earlier prefix sums were equal to <code>prefix[j] - k</code>?"</details>
<details><summary>Hint 4</summary>Keep a dict <code>{prefix_sum: how many times seen}</code>. Start it as <code>{0: 1}</code> so a subarray starting at index 0 is counted. For each number: update the running sum, add <code>seen.get(running - k, 0)</code> to the answer, then record the running sum in the dict.</details>

Goal: O(n) time, O(n) space, using one pass with a running sum and a dict.
Save your solution as `solution.py` in this folder.

## Your solution vs optimal

n = length of `nums`.

| | Approach | Time | Space |
|---|---|---|---|
| **Your solution** | For every start `i`, walk the end `j` forward with a running `total`, count each time it hits `k` | **O(n²)** | **O(1)** |
| **Optimal** | One pass with a running prefix sum and a dict that counts how often each prefix sum has appeared | **O(n)** | O(n) (the dict) |

Your brute force is correct. It matches the optimal answer on 2,000 random tests,
including negative numbers and `k = 0`. It keeps a running `total` instead of calling
`sum()` again, so you avoided the Day 5 trap, and starting `j` at `i` covers
single-element subarrays.

The problem is speed. With n = 2·10⁴ it's about 200 million steps. Locally that
took ~8 s against ~0.004 s for the optimal, so expect **Time Limit Exceeded** on
LeetCode's large tests.

### Optimal solution (Python)
```python
class Solution(object):
    def subarraySum(self, nums, k):
        seen = {0: 1}      # prefix sum -> how many times seen; 0 covers subarrays starting at index 0
        running = 0
        count = 0

        for x in nums:
            running += x
            count += seen.get(running - k, 0)          # earlier prefixes that leave exactly k
            seen[running] = seen.get(running, 0) + 1   # record AFTER the lookup

        return count
```

**Why it works.** Let `running` be the sum of everything up to the current index `j`.
The sum of a subarray `nums[i+1..j]` is `prefix[j] - prefix[i]`. Setting that equal to `k`
gives `prefix[i] = running - k`. So at each `j`, the number of subarrays ending at `j` is
"how many earlier prefix sums equal `running - k`", and the dict answers that in O(1).

Trace with `nums = [1, 2, 3], k = 3`:

| x | running | looking for `running - k` | found | count | seen after |
|---|---|---|---|---|---|
| — | 0 | — | — | 0 | `{0:1}` |
| 1 | 1 | -2 | 0 | 0 | `{0:1, 1:1}` |
| 2 | 3 | 0 | 1 (`[1,2]`) | 1 | `{0:1, 1:1, 3:1}` |
| 3 | 6 | 3 | 1 (`[3]`) | 2 | `{…, 6:1}` |

Two details:
- **`{0: 1}` to start.** This is the "empty prefix" before index 0. Without it, a subarray
  that starts at index 0 (like `[1,2]` above) has nothing to subtract and is missed.
- **Look up before you record.** If you record first, then with `k = 0` the current
  position matches itself and every index adds a fake "empty subarray".

**Takeaway:** "count subarrays with sum = k" becomes "count earlier prefix sums equal to
`running - k`". That's the prefix sum idea plus a hash map, the same lookup trick as Two Sum
(Day 1) applied to running totals. You'll see this pattern again in Subarray Sums Divisible
by K, Contiguous Array, and Path Sum III.
