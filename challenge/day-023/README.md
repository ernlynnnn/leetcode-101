# Day 23 - 739. Daily Temperatures (Medium)

Link: https://leetcode.com/problems/daily-temperatures/

Given an array of integers `temperatures` (the daily temperatures), return an array
`answer` where `answer[i]` is the number of days you have to wait after day `i` to get a
**warmer** temperature. If there is no future day that is warmer, `answer[i] = 0`.

Examples:
```
temperatures = [73,74,75,71,69,72,76,73]  -> [1,1,4,2,1,1,0,0]
temperatures = [30,40,50,60]              -> [1,1,1,0]
temperatures = [30,60,90]                 -> [1,1,0]
```

Constraints: `1 <= temperatures.length <= 10^5`; `30 <= temperatures[i] <= 100`.

## Why this one
Day 3 of the **stack** block (Days 15-30: two pointers, sliding window, stack). Day 21
designed a stack, Day 22 used one to evaluate expressions; this one introduces the
**monotonic stack**, the pattern behind "next greater element", Online Stock Span, Car
Fleet and Largest Rectangle in Histogram. It is a classic interview Medium.

The obvious double loop (for each day, scan forward until warmer) is O(n²) and will TLE
at `n = 10^5` when temperatures keep falling. Target O(n).

Open backlog: Days 7, 12-18, 20-22. If you have time for one extra, do Day 22 (Evaluate
Reverse Polish Notation): it is the stack warm-up right before this one.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Walk left to right. Some days are still "waiting" for a warmer day. When today is warm, which of the waiting days does it answer?</details>
<details><summary>Hint 2</summary>Keep the waiting days on a stack. Their temperatures are always non-increasing from bottom to top (a warmer day would already have resolved the colder ones below it).</details>
<details><summary>Hint 3</summary>Push <em>indices</em>, not temperatures, so you can compute the wait: while <code>stack</code> and <code>temperatures[stack[-1]] &lt; t</code>: <code>j = stack.pop()</code>, <code>answer[j] = i - j</code>. Then push <code>i</code>.</details>
<details><summary>Hint 4</summary>Start with <code>answer = [0] * n</code>; anything left on the stack at the end never found a warmer day, so it stays 0. Each index is pushed and popped at most once, so it's O(n) overall.</details>

Goal: O(n) time, O(n) space.
Save your solution as `solution.py` in this folder (LeetCode's template:
`class Solution:` with `def dailyTemperatures(self, temperatures: List[int]) -> List[int]:`).
