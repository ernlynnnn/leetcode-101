# 101 Days of LeetCode

A 101-day challenge: solve one LeetCode problem every day, without a break.

Started: 2026-11-28

## Progress

| Day | Date | Problem | Difficulty | Topic | Status |
|-----|------|---------|------------|-------|--------|
| 1 | 2026-11-28 | [1. Two Sum](https://leetcode.com/problems/two-sum/) | Easy | Arrays, Hash Map | Solved (brute force O(n²)); O(n) hash map pending |
| 2 | 2026-11-29 | [217. Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Arrays, Hash Set | Solved (hash set, O(n)) |
| 3 | 2026-11-30 | [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | Hashing, Strings | Solved (sorted key + list lookup, O(n²·k) worst); optimal uses a dict, O(n·k log k) |
| 4 | 2026-12-01 | [347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium | Hashing, Bucket Sort / Heap | Solved (dict count + sort, O(n log n)); optimal bucket sort O(n) |
| 5 | 2026-12-02 | [238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | Arrays, Prefix/Suffix Products | Solved (slice + multiply for each i, O(n²), likely TLE on large input); optimal prefix/suffix O(n), O(1) extra |
| 6 | 2026-12-03 | [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Medium | Prefix Sums, Hash Map | Solved (brute force running sum, O(n²), likely TLE on large input); optimal prefix sum + dict O(n) |
| 7 | 2026-12-04 | [128. Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | Hash Set | In progress (sort-based draft committed, not yet passing) |
| 8 | 2026-12-05 | [36. Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | Medium | Hashing, Matrix | Solved (3 passes with sets: rows, cols, boxes); optimal one pass, same O(1) on a fixed 9x9 |
| 9 | 2026-12-06 | [525. Contiguous Array](https://leetcode.com/problems/contiguous-array/) | Medium | Prefix Sums, Hash Map | Solved (brute force running balance, O(n²), likely TLE); optimal first-index dict O(n) |
| 10 | 2026-12-07 | [380. Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/) | Medium | Hashing, Arrays, Design | Solved (plain list, insert/remove O(n), may TLE); optimal list + dict with swap-and-pop, O(1) |
| 11 | 2026-12-08 | [523. Continuous Subarray Sum](https://leetcode.com/problems/continuous-subarray-sum/) | Medium | Prefix Sums, Hash Map | Solved (brute force running total, O(n²), likely TLE); optimal remainder dict O(n) |
| 12 | 2026-12-09 | [454. 4Sum II](https://leetcode.com/problems/4sum-ii/) | Medium | Hashing, Two Sum pattern | Assigned |
| 13 | 2026-12-10 | [554. Brick Wall](https://leetcode.com/problems/brick-wall/) | Medium | Hashing, Prefix Sums | Assigned |
| 14 | 2026-12-11 | [442. Find All Duplicates in an Array](https://leetcode.com/problems/find-all-duplicates-in-an-array/) | Medium | Arrays, Index as Hash | Assigned |
| 15 | 2026-12-12 | [167. Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Medium | Two Pointers | Assigned |
| 16 | 2026-12-13 | [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | Two Pointers, Greedy | Assigned |
| 17 | 2026-12-14 | [15. 3Sum](https://leetcode.com/problems/3sum/) | Medium | Two Pointers, Sorting | Assigned |
| 18 | 2026-12-15 | [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium | Sliding Window, Hash Set | Assigned |
| 19 | 2026-12-16 | [567. Permutation in String](https://leetcode.com/problems/permutation-in-string/) | Medium | Sliding Window (fixed size), Counting | Solved optimally (26-count sliding window, O(n)); first version sorted each window, O(n·m log m) |
| 20 | 2026-12-17 | [424. Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | Medium | Sliding Window (variable size), Counting | Assigned |
| 21 | 2026-12-18 | [155. Min Stack](https://leetcode.com/problems/min-stack/) | Medium | Stack, Design | Assigned |
| 22 | 2026-12-19 | [150. Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Medium | Stack | Assigned |
| 23 | 2026-12-20 | [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Medium | Monotonic Stack | Assigned |
| 24 | 2026-12-21 | [853. Car Fleet](https://leetcode.com/problems/car-fleet/) | Medium | Sorting, Monotonic Stack | Assigned |
| 25 | 2026-12-22 | [735. Asteroid Collision](https://leetcode.com/problems/asteroid-collision/) | Medium | Stack, Simulation | Assigned |
| 26 | 2026-12-23 | [394. Decode String](https://leetcode.com/problems/decode-string/) | Medium | Stack, Strings | Assigned |
| 27 | 2026-12-24 | [209. Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Medium | Sliding Window (variable size) | Assigned |
| 28 | 2026-12-25 | [438. Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) | Medium | Sliding Window (fixed size), Counting | Assigned |
| 29 | 2026-12-26 | [1004. Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/) | Medium | Sliding Window (variable size) | Assigned |
| 30 | 2026-12-27 | [713. Subarray Product Less Than K](https://leetcode.com/problems/subarray-product-less-than-k/) | Medium | Sliding Window (variable size), Counting | Assigned |
| 31 | 2026-12-28 | [74. Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | Medium | Binary Search, Matrix | Assigned |
| 32 | 2026-12-29 | [153. Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | Medium | Binary Search | Assigned |
| 33 | 2026-12-30 | [33. Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Medium | Binary Search | Assigned |
| 34 | 2026-12-31 | [875. Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | Medium | Binary Search on the Answer | Assigned |
| 35 | 2027-01-01 | [34. Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | Medium | Binary Search (boundaries) | Assigned |
| 36 | 2027-01-02 | [162. Find Peak Element](https://leetcode.com/problems/find-peak-element/) | Medium | Binary Search (unsorted array) | Assigned |

## Roadmap (rough, adapts to progress)

- Days 3-14: Arrays & hashing, prefix sums (Medium) - e.g. Group Anagrams, Top K Frequent Elements, Product of Array Except Self, Longest Consecutive Sequence, Subarray Sum Equals K
- Days 15-30: Two pointers, sliding window, stack (Medium)
- Days 31-45: Binary search, linked lists (Medium)
- Days 46-65: Trees, BFS/DFS, recursion (Medium)
- Days 66-80: Heaps, backtracking, graphs (Medium, occasional easier Hard)
- Days 81-101: Dynamic programming, greedy, mixed review (Medium -> some Hard)

## Layout

Each day lives in its own folder under [challenge/](challenge/):

- `challenge/day-XXX/README.md` - the problem, why it was picked, hints, and a comparison with the optimal solution
- `challenge/day-XXX/solution.py` - my solution
