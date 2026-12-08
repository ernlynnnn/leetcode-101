class Solution(object):
    def checkSubarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """
        n = len(nums)
        for i in range(n):
            total = nums[i]
            for j in range(i + 1, n):    # j starts at i + 1, so every subarray has length >= 2
                total += nums[j]
                if total % k == 0:
                    return True
        return False