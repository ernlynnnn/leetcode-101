# Day 13 - 554. Brick Wall (Medium)

Link: https://leetcode.com/problems/brick-wall/

A wall has `n` rows of bricks. All rows have the same total width, but the bricks
in each row can have different widths. `wall[i]` lists the brick widths in row `i`,
left to right.

Draw one vertical line from top to bottom. If the line runs along the edge between
two bricks, it doesn't cross either of them. You **can't** draw the line on the
left or right edge of the wall.

Return the **smallest number of bricks** the line has to cross.

Examples:
- `wall = [[1,2,2,1],[3,1,2],[1,3,2],[2,4],[3,1,2],[1,3,1,1]]` -> `2`
  (a line at position 4 passes through gaps in 4 of the 6 rows)
- `wall = [[1],[1],[1]]` -> `3` (no gaps inside the wall, so it crosses every row)

Constraints: `1 <= n <= 10^4`, `1 <= wall[i].length <= 10^4`,
total number of bricks `<= 2 * 10^4`, `1 <= wall[i][j] <= 2^31 - 1`.

## Why this one
It mixes the two ideas from Days 3-12: **running sums** (Days 6, 9, 11) and
**counting with a dict** (Days 4, 12). It's a short, common interview question,
and the last arrays-and-hashing problem before the two-pointer days.

A brute force that tries every possible x position won't work: the wall can be up
to 2^31 wide. Ask yourself which positions are worth checking at all.

Day 12 (4Sum II) is still open. If you haven't done it, do it first: it's the
same "count in a dict" skill.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Flip the question: crossing the fewest bricks is the same as passing through the <strong>most gaps</strong>. Answer = <code>number of rows - most gaps at one position</code>.</details>
<details><summary>Hint 2</summary>A gap in a row is at a running sum of that row's widths. Row <code>[1,2,2,1]</code> has gaps at 1, 3 and 5. Skip the last brick, because its right edge is the wall's edge.</details>
<details><summary>Hint 3</summary>Keep one dict for the whole wall: <code>gaps[position] += 1</code> for each gap in each row. Then take the largest count (use 0 if the dict is empty).</details>

Goal: O(total bricks) time, O(total bricks) space, using one pass and one dict.
Save your solution as `solution.py` in this folder.
