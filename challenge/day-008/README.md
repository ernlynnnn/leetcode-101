# Day 8 - 36. Valid Sudoku (Medium)

Link: https://leetcode.com/problems/valid-sudoku/

Determine if a `9 x 9` Sudoku board is **valid**. Only the filled cells need to be
checked, using these rules:

1. Each **row** contains the digits `1-9` at most once.
2. Each **column** contains the digits `1-9` at most once.
3. Each of the nine `3 x 3` **boxes** contains the digits `1-9` at most once.

Empty cells are `"."`. The board does **not** need to be solvable, only valid so far.

Example (valid):
```
[["5","3",".",".","7",".",".",".","."]
,["6",".",".","1","9","5",".",".","."]
,[".","9","8",".",".",".",".","6","."]
,["8",".",".",".","6",".",".",".","3"]
,["4",".",".","8",".","3",".",".","1"]
,["7",".",".",".","2",".",".",".","6"]
,[".","6",".",".",".",".","2","8","."]
,[".",".",".","4","1","9",".",".","5"]
,[".",".",".",".","8",".",".","7","9"]]
-> true
```
If the top-left `"5"` were an `"8"`, the answer would be `false`: the first column
and the top-left box would both have two 8s.

Constraints: `board.length == 9`, `board[i].length == 9`, each cell is a digit `1-9` or `"."`.

## Why this one
It's another "arrays & hashing" staple, and it uses the **hash set duplicate check**
from Day 2. This time you need 27 of them (9 rows, 9 columns, 9 boxes). The new
skill is **turning a position into a key**: which box does cell `(r, c)` belong to?

Day 7 (Longest Consecutive Sequence) is still open, so this one is a bit lighter.
There's no "fast enough" trap here because the board is always 9x9. Finish Day 7
too if you can.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Start simple: write a helper that takes a list of 9 cells and returns whether any digit repeats (skip the <code>"."</code>s). Then call it on every row, every column, and every box.</details>
<details><summary>Hint 2</summary>A row is <code>board[r]</code>. A column is <code>[board[r][c] for r in range(9)]</code>. For boxes, loop over the top-left corners <code>(0,0), (0,3), (0,6), (3,0), ...</code> and collect the 3x3 cells.</details>
<details><summary>Hint 3</summary>One-pass version: keep 9 sets for rows, 9 for columns, 9 for boxes. Walk every cell once and check/add the digit to its row set, column set, and box set.</details>
<details><summary>Hint 4</summary>Cell <code>(r, c)</code> is in box <code>(r // 3, c // 3)</code>. As a single index 0-8 that's <code>(r // 3) * 3 + c // 3</code>. You can use that tuple or index as a dict key.</details>

Goal: check every filled cell once, using sets (or a dict of sets) for rows, columns and boxes.
Save your solution as `solution.py` in this folder.

## Your solution vs optimal

The board is always 9x9, so technically everything is O(1). Counted per cell (81 cells):

| | Approach | Time | Space |
|---|---|---|---|
| **Your solution** | Three separate passes: rows, then columns, then the nine 3x3 boxes, each with a fresh `seen` set | **O(81·3)**: each cell is visited 3 times | **O(9)**: one set at a time |
| **Optimal** | One pass over the cells, checking the row, column and box sets together | **O(81)**: each cell visited once | O(81·3) worst case, 27 sets |

Your solution is correct and passes. It is a perfectly good interview answer: the
three loops are easy to read and the `box_r`/`box_c` stepping by 3 is clean. The
one-pass version doesn't change the Big-O here. It's worth knowing because the
`(r // 3, c // 3)` box index comes up again in grid problems.

### Optimal solution (Python)
```python
from collections import defaultdict

class Solution(object):
    def isValidSudoku(self, board):
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)    # key: (r // 3, c // 3)

        for r in range(9):
            for c in range(9):
                d = board[r][c]
                if d == ".":
                    continue
                box = (r // 3, c // 3)
                if d in rows[r] or d in cols[c] or d in boxes[box]:
                    return False
                rows[r].add(d)
                cols[c].add(d)
                boxes[box].add(d)

        return True
```

**Takeaway:** when you need "no duplicates within each group", give every group its
own set and compute a key that tells you which group a cell is in.
