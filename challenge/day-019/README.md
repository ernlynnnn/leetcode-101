# Day 19 - 567. Permutation in String (Medium)

Link: https://leetcode.com/problems/permutation-in-string/

Given two strings `s1` and `s2`, return `True` if `s2` contains a **permutation** of `s1`
as a substring, otherwise `False`. In other words: does some contiguous chunk of `s2` use
exactly the same letters, with the same counts, as `s1`?

Examples:
- `s1 = "ab", s2 = "eidbaooo"` -> `True` (`"ba"` is in `s2`)
- `s1 = "ab", s2 = "eidboaoo"` -> `False`
- `s1 = "adc", s2 = "dcda"` -> `True` (`"cda"`)

Constraints: `1 <= s1.length, s2.length <= 10^4`, both strings are lowercase English letters.

## Why this one
Second **sliding window** problem. Yesterday's window (Day 18) changed size; this one is a
**fixed-size** window: it is always `len(s1)` long and just slides one step at a time. That
is the easier of the two window shapes, and it reuses the "same letter counts" idea from
Day 3 (Group Anagrams), so it should feel familiar.

Sorting every window of `s2` works but costs O(n · m log m). Target O(n).

Open backlog: Days 7, 12-18. If you have time for one extra, do Day 18 first: it pairs
directly with today's problem.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Two strings are permutations of each other exactly when their letter counts match. Count <code>s1</code> once (a list of 26 ints or a <code>Counter</code>).</details>
<details><summary>Hint 2</summary>Count the first <code>len(s1)</code> letters of <code>s2</code>. If the counts match, return <code>True</code>.</details>
<details><summary>Hint 3</summary>Slide the window one step: add the new letter on the right (<code>count[s2[i]] += 1</code>) and remove the letter that fell off the left (<code>count[s2[i - len(s1)]] -= 1</code>). Compare again. Don't recount the whole window.</details>
<details><summary>Hint 4</summary>Comparing two 26-length lists is O(26) = O(1), so the whole thing is O(n). Bonus: keep a <code>matches</code> counter (how many of the 26 letters currently agree) and update it on each add/remove, so each step is truly O(1).</details>

Edge case: if `len(s1) > len(s2)`, the answer is `False` immediately.

Goal: O(n) time (n = `len(s2)`), O(1) extra space (26 counters).
Save your solution as `solution.py` in this folder.
