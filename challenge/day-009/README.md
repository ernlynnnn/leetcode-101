# Day 9 - 525. Contiguous Array (Medium)

Link: https://leetcode.com/problems/contiguous-array/

Given a binary array `nums` (only `0`s and `1`s), return the **maximum length of a
contiguous subarray** with an **equal number of 0s and 1s**.

Examples:
- `nums = [0,1]` -> `2`
- `nums = [0,1,0]` -> `2`  (`[0,1]` or `[1,0]`)
- `nums = [0,1,1,1,1,1,0,0,0]` -> `6`  (`[1,1,1,0,0,0]`)

Constraints: `1 <= nums.length <= 10^5`, `nums[i]` is `0` or `1`.

## Why this one
On Day 6 (Subarray Sum Equals K) you got a correct answer with brute force, but the
**prefix sum + dict** idea was the part still missing. This problem uses the same
pattern with a small change, so it's a good second try at it before the roadmap
moves on to two pointers and sliding window.

The new parts: you need the **longest** subarray, not a **count**. And you have to
spot that "equal 0s and 1s" is really a "sum = 0" question.

Days 7 and 8 are still open, so get today's working first, then go back to them.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Brute force: for every start <code>i</code>, walk the end <code>j</code> forward and keep running counts of 0s and 1s. Every time they're equal, update the best length. That's O(n²). With n = 10⁵ it will time out, but it's a good way to check yourself.</details>
<details><summary>Hint 2</summary>Treat every <code>0</code> as <code>-1</code>. Now "equal 0s and 1s" means "the subarray sums to 0".</details>
<details><summary>Hint 3</summary>Keep a running sum. If the running sum at index <code>j</code> is the same as it was at an earlier index <code>i</code>, then everything in <code>nums[i+1..j]</code> sums to 0. That subarray has length <code>j - i</code>.</details>
<details><summary>Hint 4</summary>To get the <strong>longest</strong> subarray, you want the <strong>earliest</strong> index for each running sum. Keep a dict <code>{running_sum: first index seen}</code> and only store a sum the first time you see it. Start with <code>{0: -1}</code> so a subarray that starts at index 0 is counted.</details>

Goal: O(n) time, O(n) space, using one pass with a running sum and a dict of first positions.
Save your solution as `solution.py` in this folder.

## Your solution vs optimal

n = length of `nums`.

| | Approach | Time | Space |
|---|---|---|---|
| **Your solution** | For every start `i`, walk `j` forward with a running balance (+1 for 1, -1 for 0) and record the length whenever it hits 0 | **O(n²)** | **O(1)** |
| **Optimal** | One pass with a running balance and a dict of the first index where each balance appeared | **O(n)** | O(n) (the dict) |

Your brute force is correct. It matches the optimal answer on 2,000 random tests.
Turning 0s into -1 is the key insight of this problem, and you found it.

The problem is speed. n can be 10⁵. Locally n = 2·10⁴ already took ~9.5 s, so expect
**Time Limit Exceeded** on LeetCode.

### Optimal solution (Python)
```python
class Solution(object):
    def findMaxLength(self, nums):
        first = {0: -1}     # balance -> first index seen; -1 covers subarrays starting at 0
        balance = 0
        best = 0

        for i, x in enumerate(nums):
            balance += 1 if x == 1 else -1
            if balance in first:
                best = max(best, i - first[balance])   # same balance twice -> equal 0s and 1s in between
            else:
                first[balance] = i                     # keep only the EARLIEST index

        return best
```

**Why it works.** If the balance is the same at index `i` and later at index `j`, the
numbers between them added up to 0, so they contain equal 0s and 1s. To get the longest
such stretch, you compare against the earliest time you saw that balance.

**Takeaway:** same idea as Day 6 (Subarray Sum Equals K) with target 0, but you store
the *first index* instead of a *count*, because the question asks for the longest length.
