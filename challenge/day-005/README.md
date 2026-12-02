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

## Your solution vs optimal

n = length of `nums`.

| | Approach | Time | Space |
|---|---|---|---|
| **Your solution** | For every `i`, slice `nums[:i]` and `nums[i+1:]`, multiply each slice with a loop, multiply the two results | **O(n²)** | O(n) extra (the two slices) |
| Left/right lists | One forward pass builds `left[i]`, one backward pass builds `right[i]`, then `answer[i] = left[i] * right[i]` | **O(n)** | O(n) extra |
| **Optimal (follow-up)** | Store the left products straight in `answer`, then walk backward with a single `right` variable | **O(n)** | **O(1)** extra (the output doesn't count) |

Your logic is correct. It returns the right answer on every example, including the
ones with zeros, and you avoided division as the rules require. Starting both
products at `1` also handles the first and last positions (empty slice → 1).

The problem is speed. Each `i` copies two slices and multiplies about n numbers,
and you do that n times, so it's n × n. With n = 10⁴ that already took ~1.4 s
locally, and LeetCode goes up to 10⁵ (about 100× more work), so expect
**Time Limit Exceeded** on the large tests.

The waste is that you recompute work you already did. The product of everything
left of `i` is just *(the product left of `i-1`) × `nums[i-1]`*. So you only
need one multiplication per step if you keep the previous result.

Small tidy-up: the `left = []` and `right = []` lines before the loop do nothing
because the loop overwrites them right away.

### Left/right lists version (easiest to read)
```python
class Solution(object):
    def productExceptSelf(self, nums):
        n = len(nums)

        left = [1] * n                      # left[i] = product of nums[0..i-1]
        for i in range(1, n):
            left[i] = left[i - 1] * nums[i - 1]

        right = [1] * n                     # right[i] = product of nums[i+1..n-1]
        for i in range(n - 2, -1, -1):
            right[i] = right[i + 1] * nums[i + 1]

        return [l * r for l, r in zip(left, right)]
```

### Optimal solution (Python, O(1) extra space)
```python
class Solution(object):
    def productExceptSelf(self, nums):
        n = len(nums)
        answer = [1] * n

        # pass 1: answer[i] = product of everything to the LEFT of i
        for i in range(1, n):
            answer[i] = answer[i - 1] * nums[i - 1]

        # pass 2: multiply in the product of everything to the RIGHT of i
        right = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= right
            right *= nums[i]

        return answer
```

Trace with `nums = [1,2,3,4]`: pass 1 gives `[1, 1, 2, 6]`. Pass 2 goes right to
left with `right = 1, 4, 12, 24` and gives `[24, 12, 8, 6]`.

**Takeaway:** when you would recompute "everything before i" for every `i`,
keep a running total instead. Each new value is the previous one with one more
step, which turns O(n²) into O(n). This is the prefix-sum idea, and it comes back
on the next days with sums instead of products.
