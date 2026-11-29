# Day 2 — 217. Contains Duplicate (Easy)

Link: https://leetcode.com/problems/contains-duplicate/

Given an integer array `nums`, return `true` if any value appears at least twice,
and `false` if every element is distinct.

Examples:
- `nums = [1,2,3,1]` → `true`
- `nums = [1,2,3,4]` → `false`
- `nums = [1,1,1,3,3,4,3,2,4,2]` → `true`

## Why this one
On Day 1 you solved Two Sum with a clean brute force (nested loops, O(n²)) in Python.
Today's problem has the same brute-force shape, but it's the gentlest way to practise
the step you haven't taken yet: **remembering what you've already seen** in a set or
dict so a single pass is enough. Once this clicks, go back and do Two Sum in O(n).

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Brute force compares every pair — O(n²). Sorting first gets O(n log n). Can you do O(n)?</details>
<details><summary>Hint 2</summary>Walk the array once. Keep a <code>set()</code> of numbers seen so far. What do you do if the current number is already in it?</details>

Goal: O(n) time. Save your solution as `solution.<ext>` in this folder.

Bonus: update `day-001/solution.py` with the O(n) hash-map version of Two Sum.

## Your solution vs optimal

| | Approach | Time | Space |
|---|---|---|---|
| **Your solution** | One pass with a hash set, return early on the first repeat | O(n) | O(n) |
| **Optimal** | Same as yours — a hash set is the best known approach | O(n) | O(n) |

Your solution **is** the optimal one. Every number must be looked at at least once,
so O(n) time is the lower bound.

### Optimal solution (Python)
```python
class Solution(object):
    def containsDuplicate(self, nums):
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False
```

### Other approaches worth knowing
| Approach | Time | Space | Note |
|---|---|---|---|
| Brute force (compare every pair) | O(n²) | O(1) | Too slow for large inputs |
| Sort, then compare neighbours | O(n log n) | O(1)* | Use when memory is tight (*if sorting in place) |
| `return len(set(nums)) != len(nums)` | O(n) | O(n) | One line, but always builds the full set — no early exit |
