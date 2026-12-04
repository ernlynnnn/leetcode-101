# Day 7 - 128. Longest Consecutive Sequence (work in progress: sort, then count +1 steps)
class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        sorted_nums = sorted(nums) 
        print(sorted_nums)

        longest = 0 
        count = 0
        for i in range(len(sorted_nums)-1): 
            if nums[i+1] == nums[i] + 1: 
                count += 1 
                if count > longest: 
                    longest = count
        
        return longest 
