# Day 20 - 424. Longest Repeating Character Replacement (Medium)

Link: https://leetcode.com/problems/longest-repeating-character-replacement/

Given a string `s` of uppercase English letters and an integer `k`, you may change any
character to any other uppercase letter, at most `k` times in total. Return the **length**
of the longest substring that contains only one repeated letter after those changes.

Examples:
- `s = "ABAB", k = 2` -> `4` (change both `A`s to `B`, or both `B`s to `A`)
- `s = "AABABBA", k = 1` -> `4` (change the middle `A` to get `"BBBB"`)
- `s = "AAAA", k = 0` -> `4`

Constraints: `1 <= s.length <= 10^5`, `s` is uppercase English letters only,
`0 <= k <= s.length`.

## Why this one
Third **sliding window** problem, and it ties together the last two days: the window
changes size like Day 18, and you track letter counts with 26 counters like Day 19. The new
idea is the rule that decides when the window is still valid. Once that clicks, a lot of
"longest substring with at most k ..." problems become the same template.

Trying every substring is O(n²) (or worse) and will be slow at `n = 10^5`. Target O(n).

Open backlog: Days 7, 12-18. If you have time for one extra, do Day 18: today's window
grows and shrinks the same way.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>For a window, the cheapest fix is to keep its most common letter and change everything else. The number of changes needed is <code>window_length - count_of_most_common_letter</code>.</details>
<details><summary>Hint 2</summary>The window is valid when <code>window_length - max_count &lt;= k</code>. Grow <code>right</code> one step at a time, adding <code>s[right]</code> to a count of 26 letters.</details>
<details><summary>Hint 3</summary>When the window becomes invalid, remove <code>s[left]</code> from the counts and do <code>left += 1</code>. Track the largest valid window length as you go.</details>
<details><summary>Hint 4</summary>Trick: you never need to lower <code>max_count</code> when the window shrinks. A stale (too high) <code>max_count</code> can only stop the window from shrinking, never make the answer too big, because the answer only grows when a letter reaches a new real maximum. This keeps each step O(1) instead of scanning all 26 counts.</details>

Edge case: if `k >= len(s)`, the answer is just `len(s)`.

Goal: O(n) time, O(1) extra space (26 counters).
Save your solution as `solution.py` in this folder.
