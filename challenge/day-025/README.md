# Day 25 - 735. Asteroid Collision (Medium)

Link: https://leetcode.com/problems/asteroid-collision/

You are given an array `asteroids` of integers representing asteroids in a row. For each
one, the absolute value is its size and the sign is its direction (positive = moving right,
negative = moving left). All asteroids move at the same speed.

Return the state of the asteroids after all collisions:
- When two asteroids meet, the smaller one explodes.
- If both are the same size, both explode.
- Two asteroids moving in the same direction never meet.

Examples:
```
asteroids = [5,10,-5]   -> [5,10]    (10 destroys -5)
asteroids = [8,-8]      -> []        (both explode)
asteroids = [10,2,-5]   -> [10]      (-5 destroys 2, then 10 destroys -5)
asteroids = [-2,-1,1,2] -> [-2,-1,1,2]  (nobody meets)
```

Constraints: `2 <= asteroids.length <= 10^4`; `-1000 <= asteroids[i] <= 1000`;
`asteroids[i] != 0`.

## Why this one
Day 5 of the **stack** block (Days 15-30: two pointers, sliding window, stack). It uses the
same "new item keeps popping the top" loop as Daily Temperatures (Day 23), but the new item
can lose too, so the practice is in handling each case cleanly. There is no sorting or maths
to spot first, which makes it a gentler step after Car Fleet.

Rescanning the array after every collision works but is O(n²). Target O(n).

Open backlog: Days 7, 12-18, 20-24. No need to clear it all: if you have time for one extra,
do Day 22 (Evaluate Reverse Polish Notation), the most direct push/pop practice.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Walk left to right. Which pair of directions can actually collide? Only one moving right followed by one moving left.</details>
<details><summary>Hint 2</summary>Keep the survivors so far on a stack. A new left-moving asteroid meets the most recent survivor first, so only the top of the stack matters.</details>
<details><summary>Hint 3</summary>Loop while the new asteroid <code>a</code> is alive, <code>a &lt; 0</code>, the stack is not empty and <code>stack[-1] &gt; 0</code>. Compare <code>stack[-1]</code> with <code>-a</code>: smaller, equal and larger are three different outcomes.</details>
<details><summary>Hint 4</summary>Use an <code>alive = True</code> flag. Top smaller: pop and keep looping. Equal: pop and set <code>alive = False</code>. Top larger: set <code>alive = False</code>. After the loop, push <code>a</code> only if it is still alive. Each asteroid is pushed and popped at most once, so it's O(n) overall.</details>

Goal: O(n) time, O(n) space.
Save your solution as `solution.py` in this folder (LeetCode's template:
`class Solution:` with `def asteroidCollision(self, asteroids: List[int]) -> List[int]:`).
