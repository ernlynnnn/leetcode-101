# Day 10 - 380. Insert Delete GetRandom O(1) (Medium)

Link: https://leetcode.com/problems/insert-delete-getrandom-o1/

Implement a `RandomizedSet` class:

- `RandomizedSet()` creates an empty set.
- `insert(val)` adds `val` if it's not already there. Returns `True` if it was added, `False` if it was already present.
- `remove(val)` removes `val` if it's there. Returns `True` if it was removed, `False` if it wasn't present.
- `getRandom()` returns a random element. Every element must have the **same chance** of being picked. It's only called when the set has at least one element.

Each function must run in **average O(1)** time.

Example:
```
insert(1)   -> True
remove(2)   -> False   (2 isn't there)
insert(2)   -> True    set is now {1, 2}
getRandom() -> 1 or 2, each with 50% chance
remove(1)   -> True    set is now {2}
insert(2)   -> False   (2 is already there)
getRandom() -> 2
```

Constraints: `-2^31 <= val <= 2^31 - 1`, at most `2 * 10^5` calls in total.

## Why this one
It's the last "arrays & hashing" problem before the roadmap moves on to two pointers
and sliding window. It's a **design** problem: you write a small class instead of one
function, which is a common interview format you haven't tried yet.

The interesting part is that no single structure does all three jobs in O(1):
- a Python `set` does insert/remove in O(1), but can't pick a random element in O(1);
- a `list` can pick a random element in O(1) (`random.choice`), but removing from the middle is O(n).

So you combine the two. Days 7, 8 and 9 are still open; this one is shorter, so
try it first and then go back to them.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Keep a list <code>vals</code> with all the elements, so <code>getRandom</code> is just <code>random.choice(self.vals)</code>.</details>
<details><summary>Hint 2</summary>To check "is <code>val</code> already there?" in O(1), also keep a dict <code>pos</code> that maps each value to its <strong>index</strong> in <code>vals</code>.</details>
<details><summary>Hint 3</summary>Removing from the end of a list (<code>pop()</code>) is O(1). Removing from the middle is not. Can you move the element you want to delete to the end first?</details>
<details><summary>Hint 4</summary>To remove <code>val</code>: find its index <code>i = pos[val]</code>, take the <strong>last</strong> element, put it at index <code>i</code>, update its entry in <code>pos</code>, then <code>pop()</code> the list and delete <code>val</code> from <code>pos</code>. Check that it still works when <code>val</code> is itself the last element.</details>

Goal: all three operations in average O(1) time, O(n) space, using a list plus a dict of value -> index.
Save your solution as `solution.py` in this folder.
