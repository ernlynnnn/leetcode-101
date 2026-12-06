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
