# Day 16 - 11. Container With Most Water (Medium)

Link: https://leetcode.com/problems/container-with-most-water/

You get an integer array `height` of length `n`. There are `n` vertical lines; line `i`
goes from `(i, 0)` to `(i, height[i])`.

Pick two lines that, together with the x-axis, form a container holding the most water.
Return the **maximum amount of water** it can store. You may not slant the container.

The water held by lines `i < j` is `(j - i) * min(height[i], height[j])`.

Examples:
- `height = [1,8,6,2,5,4,8,3,7]` -> `49` (lines at index 1 and 8: width 7, height min(8, 7) = 7)
- `height = [1,1]` -> `1`

Constraints: `n == height.length`, `2 <= n <= 10^5`, `0 <= height[i] <= 10^4`.

## Why this one
Second two-pointer problem, and a classic interview staple. Like Day 15 you start with
one pointer at each end and move them inward, but here the rule for *which* pointer to
move is the whole puzzle. It doesn't depend on Day 15, so you can do it even if Day 15
is still open.

The brute force (try every pair) is O(n²) and will TLE at `n = 10^5`, so aim for the
one-pass version.

Open backlog: Days 7, 12, 13, 14 and 15. If you have spare time, Day 15 (Two Sum II)
is the quickest to clear and uses the same idea as today.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Start with <code>left = 0</code> and <code>right = n - 1</code>: the widest possible container. Record its area.</details>
<details><summary>Hint 2</summary>Every move inward makes the width smaller by 1. The only way to get a bigger area is to find a taller short side.</details>
<details><summary>Hint 3</summary>Move the pointer at the <b>shorter</b> line. Moving the taller one can never help: the height is still capped by the shorter line, and the width shrinks.</details>
<details><summary>Hint 4</summary>Loop while <code>left &lt; right</code>; at each step update <code>best = max(best, (right - left) * min(height[left], height[right]))</code>, then move the shorter side.</details>

Goal: O(n) time, O(1) extra space, one loop.
Save your solution as `solution.py` in this folder.
