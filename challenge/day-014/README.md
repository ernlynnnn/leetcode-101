# Day 14 - 442. Find All Duplicates in an Array (Medium)

Link: https://leetcode.com/problems/find-all-duplicates-in-an-array/

You get an integer array `nums` of length `n`. Every value is in the range `[1, n]`,
and each value appears **once or twice**. Return all the values that appear twice,
in any order.

You must write an algorithm that runs in **O(n)** time and uses only **constant
extra space** (the output list doesn't count).

Examples:
- `nums = [4,3,2,7,8,2,3,1]` -> `[2,3]`
- `nums = [1,1,2]` -> `[1]`
- `nums = [1]` -> `[]`

Constraints: `n == nums.length`, `1 <= n <= 10^5`, `1 <= nums[i] <= n`,
each element appears once or twice.

## Why this one
It's the last arrays-and-hashing day, and a gentle one: you already know how to
solve it with a set (Day 2, Contains Duplicate). Write that version first. It's
O(n) time, it passes, and it's a fine answer to give in an interview.

Then try the follow-up: **no set**. The values are all in `[1, n]`, so each value
points at a slot in the array itself. The array can be its own hash set. This
"use the index as the key" trick comes back in several later problems.

Days 7, 12 and 13 are still open. If you're short on time, do the set version
here and spend the rest on one of those.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Set version: walk the array, and if a value is already in <code>seen</code>, add it to the answer. O(n) time, O(n) space.</details>
<details><summary>Hint 2</summary>For the O(1)-space version: value <code>v</code> maps to index <code>v - 1</code>. You need a way to mark "I've seen <code>v</code>" at that index without losing the number stored there.</details>
<details><summary>Hint 3</summary>Mark by flipping the sign: set <code>nums[v - 1]</code> to negative. Use <code>abs(x)</code> when you read a value, because it may already be flipped.</details>
<details><summary>Hint 4</summary>If <code>nums[abs(x) - 1]</code> is already negative when you get there, you've seen <code>abs(x)</code> before, so it's a duplicate.</details>

Goal: O(n) time, O(1) extra space, one pass, no set or dict.
Save your solution as `solution.py` in this folder.
