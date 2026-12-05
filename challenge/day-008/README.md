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
