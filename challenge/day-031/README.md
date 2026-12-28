# Day 31 - 74. Search a 2D Matrix (Medium)

Link: https://leetcode.com/problems/search-a-2d-matrix/

You are given an `m x n` integer matrix where:
- each row is sorted in non-decreasing order, and
- the first integer of each row is greater than the last integer of the previous row.

Given an integer `target`, return `True` if it is in the matrix, otherwise `False`.
**You must write a solution in O(log(m * n)) time.**

Examples:
```
matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3   -> True
matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13  -> False
```

Constraints: `1 <= m, n <= 100`; `-10^4 <= matrix[i][j], target <= 10^4`.

## Why this one
Start of the **binary search** block (Days 31-45: binary search, linked lists). This is
plain binary search with one small twist (the data is in a grid), so it is a good place to
get the loop and its boundaries right before the trickier variants, like rotated arrays.

Checking every cell is O(m * n). It would probably pass on a grid this small, but it misses
the point of the exercise: target O(log(m * n)).

Open backlog: Days 7, 12-18, 20-30. No need to clear it all, and it is fine to start fresh
from today. If you have time for one extra, Day 18 (Longest Substring Without Repeating
Characters) is still the best pick.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Read the rows one after another, left to right. What do you notice about the order of all the numbers?</details>
<details><summary>Hint 2</summary>It is one sorted list of <code>m * n</code> numbers, cut into rows. You can binary search over positions <code>0</code> to <code>m * n - 1</code> without building that list.</details>
<details><summary>Hint 3</summary>Position <code>mid</code> is in row <code>mid // n</code>, column <code>mid % n</code>, where <code>n</code> is the number of columns.</details>
<details><summary>Hint 4</summary>Loop <code>while left &lt;= right</code> with <code>mid = (left + right) // 2</code>. If the value is too small, <code>left = mid + 1</code>; if too big, <code>right = mid - 1</code>. Forgetting the <code>+ 1</code> or <code>- 1</code> causes an infinite loop.</details>

Goal: O(log(m * n)) time, O(1) extra space.
Save your solution as `solution.py` in this folder (LeetCode's template:
`class Solution:` with `def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:`).
