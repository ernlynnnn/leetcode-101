# Day 4 — 347. Top K Frequent Elements (Medium)

Link: https://leetcode.com/problems/top-k-frequent-elements/

Given an integer array `nums` and an integer `k`, return the `k` most frequent
elements. You may return the answer in any order.

Examples:
- `nums = [1,1,1,2,2,3], k = 2` → `[1,2]`
- `nums = [1], k = 1` → `[1]`
- `nums = [1,2,1,2,1,2,3,1,3,2], k = 2` → `[1,2]`

Constraints: `1 <= nums.length <= 10^5`, `-10^4 <= nums[i] <= 10^4`,
`k` is in the range `[1, number of unique elements]`, and the answer is guaranteed to be unique.

**Follow-up:** your algorithm's time complexity must be better than O(n log n).

## Why this one
Day 3 showed you have the right instincts (sorted-string key was spot on) but
reached for a list where a dict belonged. This problem starts with the same move —
a dict that counts things — so it locks in that lesson. Then it adds a new layer:
once you have the counts, how do you pull out the top `k` **without** fully sorting?
That introduces two ideas you'll reuse all the way to Day 101: heaps and bucket sort.

## Hints (open only if stuck)
<details><summary>Hint 1</summary>Step one: count how often each number appears. A dict (or <code>collections.Counter</code>) does this in one pass.</details>
<details><summary>Hint 2</summary>Sorting the (number, count) pairs by count works and gets accepted — it's O(n log n). Get that working first, then try the follow-up.</details>
<details><summary>Hint 3</summary>A count can never be bigger than <code>len(nums)</code>. What if you made a list of buckets where <code>buckets[c]</code> holds every number that appears exactly <code>c</code> times?</details>
<details><summary>Hint 4</summary>Walk the buckets from the highest count down, collecting numbers until you have <code>k</code> of them.</details>

Goal: O(n) with bucket sort (or O(n log k) with a heap).
Save your solution as `solution.py` in this folder.

## Your solution vs optimal

n = length of `nums`, m = number of distinct values (m ≤ n).

| | Approach | Time | Space |
|---|---|---|---|
| **Your solution** | Count with a dict, sort the `(num, count)` pairs by count, take the first `k` | O(n + m log m) → **O(n log n)** worst case | O(n) |
| **Optimal** | Count with a dict, then **bucket sort** by count: `buckets[c]` = numbers seen exactly `c` times, walk from the top | **O(n)** | O(n) |
| Alternative | Count, then keep a **min-heap of size k** (`heapq.nlargest`) | O(n log k) | O(n) |

Your solution is correct and accepted, and this time you used a dict for the
counting, which was the Day 3 lesson. All the extra time comes from the sort. You
sort all m distinct numbers, but you only need the top k. That's why the follow-up
asks for better than O(n log n).

The bucket-sort trick works because a count can never be bigger than n. So instead
of comparing counts against each other, you use the count as a list index. That
"the value is small and bounded, so index by it" idea comes up a lot.

Small tidy-ups: `range(0, k)` can just be `range(k)`, and the last loop could be a
slice: `[num for num, count in pairs[:k]]`.

### Optimal solution (Python)
```python
class Solution(object):
    def topKFrequent(self, nums, k):
        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) + 1     # .get(num, 0): 0 if num isn't a key yet

        # buckets[c] holds every number that appears exactly c times (c is at most len(nums))
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, c in counts.items():
            buckets[c].append(num)

        result = []
        for c in range(len(buckets) - 1, 0, -1):     # highest count first
            for num in buckets[c]:
                result.append(num)
                if len(result) == k:
                    return result
```

### Heap version (worth knowing, comes back on Days 66+)
```python
import heapq
from collections import Counter

class Solution(object):
    def topKFrequent(self, nums, k):
        counts = Counter(nums)                         # same as your counting loop, built in
        return heapq.nlargest(k, counts, key=counts.get)
```

**Takeaway:** sorting everything to get the top k is usually more work than you
need. If the values are bounded, use buckets (O(n)). Otherwise, use a heap of
size k (O(n log k)).
