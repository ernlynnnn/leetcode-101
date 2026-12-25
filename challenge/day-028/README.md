# Day 28 - 438. Find All Anagrams in a String (Medium)

Link: https://leetcode.com/problems/find-all-anagrams-in-a-string/

Given two strings `s` and `p`, return a list of all the **start indices** in `s` where a
substring is an anagram of `p` (same letters, same counts, any order). The indices can be
returned in any order.

Examples:
```
s = "cbaebabacd", p = "abc"  -> [0,6]     ("cba" at 0, "bac" at 6)
s = "abab",       p = "ab"   -> [0,1,2]   ("ab", "ba", "ab")
s = "a",          p = "ab"   -> []        (p is longer than s)
```

Constraints: `1 <= s.length, p.length <= 3 * 10^4`; both contain lowercase letters only.

## Why this one
Still in the **two pointers / sliding window / stack** block (Days 15-30). This is a close
relative of Day 19 (Permutation in String), which you solved optimally with a 26-count
window. There you stopped at the first match; here you collect every match. Try writing it
from memory before looking at your Day 19 code: that is the real practice today.

Sorting every window works but costs O(n·m log m) and will likely TLE. Target O(n).

Open backlog: Days 7, 12-18, 20-27. No need to clear it all: if you have time for one extra,
do Day 27 (Minimum Size Subarray Sum), the next step from fixed-size to variable-size windows.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Every anagram of <code>p</code> has the same length as <code>p</code>. So what size is the window, and does it ever change?</details>
<details><summary>Hint 2</summary>Two strings are anagrams when their letter counts match. Keep two 26-slot lists: <code>need</code> for <code>p</code> and <code>have</code> for the current window.</details>
<details><summary>Hint 3</summary>When the window slides to include <code>s[i]</code>, one letter enters (<code>s[i]</code>) and one leaves (<code>s[i - m]</code>, where <code>m = len(p)</code>). Only two counts change.</details>
<details><summary>Hint 4</summary>Where does the window ending at <code>i</code> start? At <code>i - m + 1</code>. Append that whenever <code>have == need</code>, and don't forget to check the very first window (start 0). Comparing two 26-slot lists is constant time, so it's O(n) overall.</details>

Goal: O(n) time, O(1) extra space (two fixed 26-slot lists, not counting the output).
Save your solution as `solution.py` in this folder (LeetCode's template:
`class Solution:` with `def findAnagrams(self, s: str, p: str) -> List[int]:`).
