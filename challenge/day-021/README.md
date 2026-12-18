# Day 21 - 155. Min Stack (Medium)

Link: https://leetcode.com/problems/min-stack/

Design a stack that supports `push`, `pop`, `top`, and retrieving the minimum element,
**each in O(1) time**.

Implement the `MinStack` class:
- `MinStack()` initializes the stack.
- `push(val)` pushes `val` onto the stack.
- `pop()` removes the element on the top of the stack.
- `top()` returns the top element.
- `getMin()` returns the minimum element currently in the stack.

Example:
```
MinStack()
push(-2); push(0); push(-3)
getMin()  -> -3
pop()
top()     -> 0
getMin()  -> -2
```

Constraints: `-2^31 <= val <= 2^31 - 1`; `pop`, `top` and `getMin` are only called on a
non-empty stack; at most `3 * 10^4` calls in total.

## Why this one
Start of the **stack** block of the roadmap (Days 15-30: two pointers, sliding window,
stack). After three sliding window days, this switches topic with a short design problem,
like Day 10 (Insert Delete GetRandom O(1)). The key idea, storing extra info alongside each
element so you never have to rescan, comes back in many stack problems (Daily Temperatures,
Largest Rectangle in Histogram, ...).

Calling `min(self.stack)` in `getMin` works but is O(n) per call. Target O(1) for every
operation.

Open backlog: Days 7, 12-18, 20. If you have time for one extra, do Day 20: it is the
last open sliding window problem before the stack block.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>The minimum only changes when you push or pop. Can you remember what the minimum was at each point in time?</details>
<details><summary>Hint 2</summary>When you push <code>val</code>, the new minimum is <code>min(val, previous_min)</code>. Save that next to the value.</details>
<details><summary>Hint 3</summary>Push pairs <code>(val, current_min)</code> onto a single list. <code>top()</code> is <code>stack[-1][0]</code>, <code>getMin()</code> is <code>stack[-1][1]</code>. Popping a pair automatically restores the old minimum.</details>
<details><summary>Hint 4</summary>Alternative: keep a second stack of minimums, and only push to it when <code>val &lt;= min_stack[-1]</code> (note the <code>&lt;=</code> so duplicates are handled). Pop from it when the popped value equals its top.</details>

Goal: O(1) time for every operation, O(n) space.
Save your solution as `solution.py` in this folder (LeetCode's class template:
`class MinStack:` with `push`, `pop`, `top`, `getMin`).
