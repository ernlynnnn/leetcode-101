# Day 34 - 875. Koko Eating Bananas (Medium)

Link: https://leetcode.com/problems/koko-eating-bananas/

There are `n` piles of bananas; pile `i` has `piles[i]` bananas. The guards come back in
`h` hours. Koko picks an eating speed of `k` bananas per hour. Each hour she chooses one
pile and eats `k` bananas from it. If the pile has fewer than `k`, she finishes it and eats
nothing more during that hour.

Return the **smallest** integer `k` that lets her eat every banana within `h` hours.

Examples:
```
piles = [3,6,7,11], h = 8          -> 4    (1 + 2 + 2 + 3 = 8 hours; speed 3 needs 10)
piles = [30,11,23,4,20], h = 5     -> 30   (5 piles in 5 hours: one hour each)
piles = [30,11,23,4,20], h = 6     -> 23
```

Constraints: `1 <= piles.length <= 10^4`; `piles.length <= h <= 10^9`; `1 <= piles[i] <= 10^9`.

## Why this one
Fourth day of the **binary search** block (Days 31-45). So far you searched inside an array.
Today you search a **range of possible answers** instead, and `piles` is not even sorted.
This "binary search on the answer" pattern comes up often in interviews.

Trying `k = 1, 2, 3, ...` is correct, but `k` can reach 10^9, so it will likely TLE.

Open backlog: Days 7, 12-18, 20-33. No need to clear it all, and it is fine to start fresh
from today. If you have time for one extra, do Day 31 (Search a 2D Matrix): it is the
plainest binary search of the block.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Start with a helper: for a given speed <code>k</code>, how many hours does Koko need in total? One pile takes its size divided by <code>k</code>, rounded up.</details>
<details><summary>Hint 2</summary>If speed <code>k</code> is fast enough, so is every speed above it. If it is too slow, so is every speed below it. So the speeds look like: slow, slow, slow, ok, ok, ok. You want the first ok.</details>
<details><summary>Hint 3</summary>The slowest possible speed is <code>1</code>. The fastest worth trying is <code>max(piles)</code>, since she can never finish more than one pile per hour. Binary search between them.</details>
<details><summary>Hint 4</summary>Same loop shape as Day 32: <code>while left &lt; right</code>. If <code>mid</code> is fast enough it could be the answer, so <code>right = mid</code>; otherwise <code>left = mid + 1</code>. Return <code>left</code>. To round up without floats: <code>(pile + k - 1) // k</code>.</details>

Goal: O(n log m) time, where `m = max(piles)`; O(1) extra space.
Save your solution as `solution.py` in this folder (LeetCode's template:
`class Solution:` with `def minEatingSpeed(self, piles: List[int], h: int) -> int:`).
