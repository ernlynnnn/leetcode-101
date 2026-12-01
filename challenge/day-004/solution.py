# Day 4 - 347. Top K Frequent Elements (dict count + sort by count, O(n log n) time, O(n) space)
class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        counts = {num: 0 for num in nums} 

        for num in nums: 
            counts[num] += 1

        pairs = sorted(counts.items(), key=lambda item: item[1], reverse=True) 

        k_freq = []
        for i in range(0, k): 
            k_freq.append(pairs[i][0])

        return k_freq
