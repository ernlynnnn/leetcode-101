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

## Your solution vs optimal

**Your first solution** (`solution_sorting.py`): slide a window of size `len(s1)` across `s2`
one step at a time, sort each window and compare it with `sorted(s1)` (sorted once, before the loop).

- Time: **O(n · m log m)**, where n = `len(s2)` and m = `len(s1)`. There are about n windows and sorting each one costs O(m log m). Passes, but slows down when `s1` is long.
- Space: **O(m)** for the sorted copy of each window.

**Optimal: fixed-size sliding window with letter counts.** Keep 26 counters for the current
window. When the window slides, only two letters change: add the one that enters and remove
the one that leaves.

```python
class Solution(object):
    def checkInclusion(self, s1, s2):
        m = len(s1)
        if m > len(s2):
            return False

        need = [0] * 26
        have = [0] * 26
        for ch in s1:
            need[ord(ch) - ord('a')] += 1
        for ch in s2[:m]:
            have[ord(ch) - ord('a')] += 1
        if have == need:
            return True

        for i in range(m, len(s2)):
            have[ord(s2[i]) - ord('a')] += 1        # letter entering on the right
            have[ord(s2[i - m]) - ord('a')] -= 1    # letter leaving on the left
            if have == need:
                return True
        return False
```

- Time: **O(n)**. Each slide is O(1) work, plus a 26-item list compare (constant).
- Space: **O(1)**, just two lists of 26 counters.

Main lesson: don't rebuild each window from scratch. Update it with what enters and what leaves.

**Your second solution** (`solution.py`): you rewrote it as the counting sliding window, the
same approach as the optimal one above. **O(n) time, O(1) space.** You've reached the optimal.
