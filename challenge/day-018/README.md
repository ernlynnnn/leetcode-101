# Day 18 - 3. Longest Substring Without Repeating Characters (Medium)

Link: https://leetcode.com/problems/longest-substring-without-repeating-characters/

Given a string `s`, return the **length** of the longest substring that has no repeating
characters. A substring is contiguous (unlike a subsequence).

Examples:
- `s = "abcabcbb"` -> `3` (`"abc"`)
- `s = "bbbbb"` -> `1` (`"b"`)
- `s = "pwwkew"` -> `3` (`"wke"`; `"pwke"` is a subsequence, not a substring)
- `s = ""` -> `0`

Constraints: `0 <= s.length <= 5 * 10^4`, `s` consists of English letters, digits,
symbols and spaces.

## Why this one
First **sliding window** problem, the next block on the roadmap after two pointers. A
sliding window is two pointers moving in the *same* direction: `right` grows the window,
`left` shrinks it whenever the window breaks a rule (here: a repeated character). It also
reuses your hashing skills from Days 3-14 to track what is inside the window.

It is one of the most-asked interview questions. Checking every substring is O(n³)
(or O(n²) with a set), which will be slow at `n = 5 * 10^4`. Target O(n).

Open backlog: Days 7, 12, 13, 14, 15, 16 and 17. If you only have time for one extra,
Day 15 (Two Sum II) is the quickest and unlocks Day 17 (3Sum).

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Keep a window <code>s[left:right+1]</code> that never contains a repeat. Move <code>right</code> one step at a time; the answer is the biggest window size you ever see.</details>
<details><summary>Hint 2</summary>Keep a <code>set</code> of the characters in the window. When <code>s[right]</code> is already in the set, remove <code>s[left]</code> and do <code>left += 1</code> until it isn't. Then add <code>s[right]</code>.</details>
<details><summary>Hint 3</summary>Each character is added once and removed at most once, so the whole thing is O(n) even though there is a loop inside a loop.</details>
<details><summary>Hint 4</summary>Faster variant: store a dict <code>last_seen[ch] = index</code>. On a repeat, jump <code>left = max(left, last_seen[ch] + 1)</code> instead of stepping. The <code>max</code> matters: a stale index from before <code>left</code> must not move the window backwards (try <code>"abba"</code>).</details>

Goal: O(n) time, O(min(n, alphabet)) extra space.
Save your solution as `solution.py` in this folder.
