# Day 5 — 238. Product of Array Except Self (Medium)

Link: https://leetcode.com/problems/product-of-array-except-self/

Given an integer array `nums`, return an array `answer` such that `answer[i]` is
equal to the product of all the elements of `nums` except `nums[i]`.

The product of any prefix or suffix of `nums` is guaranteed to fit in a 32-bit integer.

**You must write an algorithm that runs in O(n) time and without using the division operation.**

Examples:
- `nums = [1,2,3,4]` → `[24,12,8,6]`
- `nums = [-1,1,0,-3,3]` → `[0,0,9,0,0]`

Constraints: `2 <= nums.length <= 10^5`, `-30 <= nums[i] <= 30`.

**Follow-up:** can you solve it in O(1) extra space? (The output array does not count as extra space.)

## Why this one
Days 3-4 were both "build a dict, then use it". You've got that down now: Day 4
went straight to a dict for counting. This problem has **no hashing at all**. It
introduces **prefix/suffix products**, the same idea behind prefix sums, which
the roadmap uses next (Subarray Sum Equals K). The "no division" rule takes away
the obvious shortcut, so you have to think about what is on the *left* of `i` and
what is on the *right* of `i` separately.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Brute force (for each i, multiply everything else) is O(n²) and will time out. Get the idea right before writing code.</details>
<details><summary>Hint 2</summary><code>answer[i]</code> = (product of everything to the <b>left</b> of i) × (product of everything to the <b>right</b> of i).</details>
<details><summary>Hint 3</summary>Build a <code>left</code> list in one pass going forward and a <code>right</code> list in one pass going backward. <code>left[0] = 1</code> and <code>right[n-1] = 1</code> (nothing on that side).</details>
<details><summary>Hint 4 (follow-up)</summary>Store the left products directly in <code>answer</code>. Then walk backward keeping the right product in a single variable and multiply it in.</details>

Goal: O(n) time with left/right lists, then try O(1) extra space for the follow-up.
Save your solution as `solution.py` in this folder.
