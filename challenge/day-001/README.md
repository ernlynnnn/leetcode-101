# Day 1 — 1. Two Sum (Easy)

Link: https://leetcode.com/problems/two-sum/

Given an array of integers `nums` and an integer `target`, return the indices of
the two numbers that add up to `target`. Exactly one solution exists; you may not
use the same element twice.

Example: `nums = [2,7,11,15], target = 9` → `[0,1]`

## Why this one
Your repo has no solutions yet, so we start with the classic warm-up. It teaches
the single most reused trick on LeetCode: trading memory for speed with a hash map.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>The brute force checks every pair — O(n²). Can you do one pass?</details>
<details><summary>Hint 2</summary>For each number x, you need to know whether `target - x` was already seen, and where.</details>

Goal: O(n) time. Save your solution as `solution.<ext>` in this folder.

## Your solution vs optimal

| | Approach | Time | Space |
|---|---|---|---|
| **Your solution** | Nested loops: for each number, scan the rest for `target - x` | O(n²) | O(1) |
| **Optimal** | One pass with a hash map of `value → index` | O(n) | O(n) |

The optimal version trades memory for speed: instead of re-scanning the array to find
the complement, it remembers every number it has seen in a dict, so each lookup is O(1).

### Optimal solution (Python)
```python
class Solution(object):
    def twoSum(self, nums, target):
        seen = {}  # value -> index
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
```

Note: check for the complement **before** adding the current number, so the same
element is never used twice (e.g. `nums = [3, 2, 4], target = 6`).
