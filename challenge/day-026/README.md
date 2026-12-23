# Day 26 - 394. Decode String (Medium)

Link: https://leetcode.com/problems/decode-string/

Given an encoded string `s`, return its decoded version. The rule is `k[text]`: the `text`
inside the brackets is repeated exactly `k` times. Brackets can be nested.

The input is always valid: brackets match, there are no extra spaces, `k` is a positive
integer, and digits only ever appear as repeat counts.

Examples:
```
s = "3[a]2[bc]"      -> "aaabcbc"
s = "3[a2[c]]"       -> "accaccacc"
s = "2[abc]3[cd]ef"  -> "abcabccdcdcdef"
```

Constraints: `1 <= s.length <= 30`; `s` contains lowercase letters, digits and `[]`;
every `k` is in `[1, 300]`; the output is at most `10^5` characters long.

## Why this one
Day 6 of the **stack** block (Days 15-30: two pointers, sliding window, stack). So far the
stack has held values you compare or combine; here it saves your *unfinished work* while you
deal with something nested, then restores it. That is the same idea as recursion, which
comes up again with trees (Days 46-65).

The input is tiny, so there is no speed trap: the practice is in tracking state cleanly.

Open backlog: Days 7, 12-18, 20-25. No need to clear it all: if you have time for one extra,
do Day 18 (Longest Substring Without Repeating Characters). Your Day 19 sliding window was
already optimal, so it should feel familiar.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>In <code>3[a2[c]]</code>, the inner bracket closes first even though it opened last. Which data structure gives you the most recently opened thing first?</details>
<details><summary>Hint 2</summary>Keep two variables: <code>cur</code>, the text built at the current level, and <code>num</code>, the repeat count being read. There are four kinds of character to handle: digit, <code>[</code>, <code>]</code> and letter.</details>
<details><summary>Hint 3</summary>Counts can have several digits (<code>100[a]</code>), so build them up: <code>num = num * 10 + int(ch)</code>.</details>
<details><summary>Hint 4</summary>On <code>[</code>: push <code>(cur, num)</code>, then reset both. On <code>]</code>: <code>prev, k = stack.pop()</code>, then <code>cur = prev + cur * k</code>. On a letter: add it to <code>cur</code>. At the end, <code>cur</code> is the answer.</details>

Goal: about O(n + output length) time and space (repeated string copying adds a little for
deep nesting, which is fine here).
Save your solution as `solution.py` in this folder (LeetCode's template:
`class Solution:` with `def decodeString(self, s: str) -> str:`).
