# Day 4 — 347. Top K Frequent Elements (Medium)

Link: https://leetcode.com/problems/top-k-frequent-elements/

Given an integer array `nums` and an integer `k`, return the `k` most frequent
elements. You may return the answer in any order.

Examples:
- `nums = [1,1,1,2,2,3], k = 2` → `[1,2]`
- `nums = [1], k = 1` → `[1]`
- `nums = [1,2,1,2,1,2,3,1,3,2], k = 2` → `[1,2]`

Constraints: `1 <= nums.length <= 10^5`, `-10^4 <= nums[i] <= 10^4`,
`k` is in the range `[1, number of unique elements]`, and the answer is guaranteed to be unique.

**Follow-up:** your algorithm's time complexity must be better than O(n log n).

## Why this one
Day 3 showed you have the right instincts (sorted-string key was spot on) but
reached for a list where a dict belonged. This problem starts with the same move —
a dict that counts things — so it locks in that lesson. Then it adds a new layer:
once you have the counts, how do you pull out the top `k` **without** fully sorting?
That introduces two ideas you'll reuse all the way to Day 101: heaps and bucket sort.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Step one: count how often each number appears. A dict (or <code>collections.Counter</code>) does this in one pass.</details>
<details><summary>Hint 2</summary>Sorting the (number, count) pairs by count works and gets accepted — it's O(n log n). Get that working first, then try the follow-up.</details>
<details><summary>Hint 3</summary>A count can never be bigger than <code>len(nums)</code>. What if you made a list of buckets where <code>buckets[c]</code> holds every number that appears exactly <code>c</code> times?</details>
<details><summary>Hint 4</summary>Walk the buckets from the highest count down, collecting numbers until you have <code>k</code> of them.</details>

Goal: O(n) with bucket sort (or O(n log k) with a heap).
Save your solution as `solution.py` in this folder.
