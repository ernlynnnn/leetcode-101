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
