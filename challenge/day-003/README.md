# Day 3 — 49. Group Anagrams (Medium)

Link: https://leetcode.com/problems/group-anagrams/

Given an array of strings `strs`, group the anagrams together. You can return the
answer in any order. An anagram is a word formed by rearranging the letters of
another word, using all the original letters exactly once.

Examples:
- `strs = ["eat","tea","tan","ate","nat","bat"]` → `[["bat"],["nat","tan"],["ate","eat","tea"]]`
- `strs = [""]` → `[[""]]`
- `strs = ["a"]` → `[["a"]]`

Constraints: `1 <= strs.length <= 10^4`, `0 <= strs[i].length <= 100`, lowercase English letters only.

## Why this one
Days 1–2 were Easy and you handled them cleanly — Day 2 was already the optimal
hash-set solution. This is the natural first Medium step: it's still "hash map +
one pass", but now **you** have to design the key. Choosing what to hash (a
canonical form of each word) is the core skill behind most Medium hashing problems.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Two words are anagrams exactly when they look the same after some transformation. What transformation makes "eat", "tea" and "ate" identical?</details>
<details><summary>Hint 2</summary>Use a dict that maps a key → list of words. <code>collections.defaultdict(list)</code> saves you the "is the key there yet?" check.</details>
<details><summary>Hint 3</summary>Lists can't be dict keys, but tuples and strings can. <code>"".join(sorted(word))</code> or a tuple of 26 letter counts both work.</details>

Goal: O(n · k log k) or better (n = number of words, k = max word length).
Save your solution as `solution.py` in this folder.

## Your solution vs optimal

n = number of words, k = max word length, g = number of distinct groups (g ≤ n).

| | Approach | Time | Space |
|---|---|---|---|
| **Your solution** | Sorted string as the key; keys kept in a **list** (`group`), positions in `temp`, then a second pass fills the groups | O(n · (k log k + g · k)) → **O(n² · k)** worst case | O(n · k) |
| **Optimal** | Sorted string as the key, stored in a **dict** of key → list of words, one pass | O(n · k log k) | O(n · k) |

Your key idea is exactly right: `"".join(sorted(word))` is the standard key. The
slowdown comes from where you keep the keys. `sorted_str not in group` and
`group.index(sorted_str)` each scan the whole `group` list, which is O(g) string
comparisons per word. When every word is its own group (g = n), the whole thing
becomes quadratic. A dict looks the key up in O(1) on average, so it removes that
scan. It also means you no longer need `temp` or the second loop.

Small tidy-ups: `idx` is computed but unused (`temp.append(idx)` would avoid calling
`.index()` twice), and `arr = []` at the top is overwritten later.

### Optimal solution (Python)
```python
from collections import defaultdict

class Solution(object):
    def groupAnagrams(self, strs):
        groups = defaultdict(list)          # sorted word -> list of anagrams
        for word in strs:
            key = "".join(sorted(word))
            groups[key].append(word)        # new key? defaultdict creates [] for you
        return list(groups.values())
```

### Other approaches worth knowing
| Approach | Time | Space | Note |
|---|---|---|---|
| Letter-count key: `tuple` of 26 counts | O(n · k) | O(n · k) | Avoids sorting; asymptotically fastest. A tuple (not a list) because dict keys must be hashable |
| Compare every pair with `sorted(a) == sorted(b)` | O(n² · k log k) | O(n · k) | Brute force; too slow for 10⁴ words |

```python
# Letter-count key variant
def groupAnagrams(self, strs):
    groups = defaultdict(list)
    for word in strs:
        count = [0] * 26                    # [0] * 26 is fine: ints, not lists!
        for c in word:
            count[ord(c) - ord('a')] += 1
        groups[tuple(count)].append(word)
    return list(groups.values())
```

**Takeaway:** whenever you write `x in some_list` or `some_list.index(x)` inside a
loop, ask whether a dict or set could do that lookup in O(1).
