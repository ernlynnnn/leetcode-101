# Day 22 - 150. Evaluate Reverse Polish Notation (Medium)

Link: https://leetcode.com/problems/evaluate-reverse-polish-notation/

You are given an array of strings `tokens` that represents an arithmetic expression in
[Reverse Polish Notation](https://en.wikipedia.org/wiki/Reverse_Polish_notation)
(the operator comes *after* its two operands). Evaluate it and return the integer result.

- Valid operators are `+`, `-`, `*` and `/`.
- Each operand is an integer or another expression.
- Division between two integers **truncates toward zero**.
- There is no division by zero, and the input is always a valid RPN expression.
- The answer and every intermediate result fit in a 32-bit integer.

Examples:
```
tokens = ["2","1","+","3","*"]                 -> 9    ((2 + 1) * 3)
tokens = ["4","13","5","/","+"]                -> 6    (4 + (13 / 5))
tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]  -> 22
```

Constraints: `1 <= tokens.length <= 10^4`; each token is an operator or an integer in
`[-200, 200]`.

## Why this one
Day 2 of the **stack** block (Days 15-30: two pointers, sliding window, stack). Min Stack
(Day 21) was about *designing* a stack; this one is about *using* a stack to process input
left to right, the pattern behind expression parsing, Valid Parentheses, Asteroid Collision
and Decode String. It is a classic, approachable Medium: the algorithm is short once you
see it, and the traps are in the details (operand order and Python's division).

Open backlog: Days 7, 12-18, 20, 21. If you have time for one extra, do Day 21 (Min Stack):
it is the warm-up for this stack block.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Read tokens left to right. When you see a number, you can't use it yet, so save it somewhere. Which saved numbers does an operator need?</details>
<details><summary>Hint 2</summary>An operator always uses the two <em>most recently</em> saved values. "Most recent first" means a stack.</details>
<details><summary>Hint 3</summary>On an operator: <code>b = stack.pop()</code>, then <code>a = stack.pop()</code>, and push <code>a op b</code>. Order matters for <code>-</code> and <code>/</code>: the first value popped is the <em>right</em> operand.</details>
<details><summary>Hint 4</summary>Python's <code>//</code> floors toward negative infinity (<code>-7 // 2 == -4</code>), but the problem wants truncation toward zero (<code>-3</code>). Use <code>int(a / b)</code>.</details>

Goal: O(n) time, O(n) space.
Save your solution as `solution.py` in this folder (LeetCode's template:
`class Solution:` with `def evalRPN(self, tokens: List[str]) -> int:`).
