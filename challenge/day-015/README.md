# Day 15 - 167. Two Sum II - Input Array Is Sorted (Medium)

Link: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

You get a **1-indexed** array `numbers` that is sorted in non-decreasing order, and a
`target`. Find two numbers that add up to `target` and return their indices as
`[index1, index2]` (1-indexed, `index1 < index2`).

There is **exactly one** solution, and you can't use the same element twice.
Your solution must use only **constant extra space**.

Examples:
- `numbers = [2,7,11,15], target = 9` -> `[1,2]`
- `numbers = [2,3,4], target = 6` -> `[1,3]`
- `numbers = [-1,0], target = -1` -> `[1,2]`

Constraints: `2 <= numbers.length <= 3 * 10^4`, `-1000 <= numbers[i] <= 1000`,
`numbers` is sorted in non-decreasing order, `-1000 <= target <= 1000`,
exactly one valid answer exists.

## Why this one
Day 15 opens the **two pointers** block. It's Day 1 (Two Sum) again, with one
change: the array is sorted, and you may not use a dict. That forces the new idea
instead of the hash map you already know, so it's the cleanest first two-pointer
problem.

It's a short one on purpose. Days 7, 12, 13 and 14 are still open; if you have
time left, pick one of those up after this.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Start with one pointer at the left end and one at the right end. Look at <code>numbers[left] + numbers[right]</code>.</details>
<details><summary>Hint 2</summary>If the sum is too small, which pointer can you move to make it bigger? If it's too big, which pointer makes it smaller?</details>
<details><summary>Hint 3</summary>Too small: <code>left += 1</code>. Too big: <code>right -= 1</code>. Equal: return <code>[left + 1, right + 1]</code> (the answer is 1-indexed).</details>
<details><summary>Hint 4</summary>Why you never skip the answer: if the sum is too big, <code>numbers[right]</code> is too big even with the smallest number still in play, so it can't be part of any answer. Drop it.</details>

Goal: O(n) time, O(1) extra space, one loop, no dict or set.
Save your solution as `solution.py` in this folder.
