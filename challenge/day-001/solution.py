# Day 1 - 1. Two Sum (brute force, O(n^2) time, O(1) space)
class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """

        for i in range(len(nums)):
            remain = target - nums[i]
            for j in range(i+1, len(nums)):
                if nums[j] == remain:
                    return (i, j)
