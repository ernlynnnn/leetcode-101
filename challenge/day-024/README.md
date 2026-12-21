# Day 24 - 853. Car Fleet (Medium)

Link: https://leetcode.com/problems/car-fleet/

There are `n` cars on a one-lane road heading to the same destination at mile `target`.
You are given two integer arrays `position` and `speed`, both of length `n`, where
`position[i]` is the starting mile of car `i` and `speed[i]` is its speed in miles per hour.

A car can never pass another car ahead of it. It can catch up and then drive bumper to
bumper at the **slower** car's speed. A **car fleet** is a non-empty set of cars driving at
the same position and speed; a single car is also a fleet. If a car catches up to a fleet
exactly at `target`, it still counts as part of that fleet.

Return the number of car fleets that arrive at the destination.

Examples:
```
target = 12, position = [10,8,0,5,3], speed = [2,4,1,1,3]  -> 3
target = 10, position = [3],          speed = [3]          -> 1
target = 100, position = [0,2,4],     speed = [4,2,1]      -> 1
```

Constraints: `1 <= n <= 10^5`; `0 < target <= 10^6`; `0 <= position[i] < target`;
all `position` values are unique; `0 < speed[i] <= 10^6`.

## Why this one
Day 4 of the **stack** block (Days 15-30: two pointers, sliding window, stack). Day 23
introduced the monotonic stack; Car Fleet is the next classic step: sort first, then keep a
stack of "fleet leaders" where each new car either merges into the fleet ahead or starts a
new one. It's a common interview Medium and a nice mix of sorting + stack reasoning.

Simulating the cars mile by mile is far too slow. Target O(n log n) (the sort dominates).

Open backlog: Days 7, 12-18, 20-23. If you only have time for one extra, do Day 23
(Daily Temperatures): it is the monotonic-stack warm-up this one builds on.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>You don't need to simulate. For each car, compute the time it would take to reach the target <em>alone</em>: <code>(target - position) / speed</code>.</details>
<details><summary>Hint 2</summary>Sort cars by position, closest to the target first. A car can only be blocked by cars ahead of it (closer to the target).</details>
<details><summary>Hint 3</summary>Walk from the front car backwards. If a car's arrival time is <code>&lt;=</code> the time of the fleet directly ahead, it catches up and joins that fleet (its own time no longer matters). Otherwise it is slower and forms a new fleet.</details>
<details><summary>Hint 4</summary>Keep a stack of fleet arrival times: push a car's time only if it is greater than <code>stack[-1]</code>. The answer is <code>len(stack)</code>. (A single variable for "slowest time ahead" works too.)</details>

Goal: O(n log n) time, O(n) space.
Save your solution as `solution.py` in this folder (LeetCode's template:
`class Solution:` with `def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:`).
