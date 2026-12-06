# Day 9 - 525. Contiguous Array (brute force: every start i, running balance to every end j, O(n^2) time, O(1) space)
class Solution(object):
    def findMaxLength(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        best = 0
        n = len(nums)
        for i in range(n):
            balance = 0               # +1 for a 1, -1 for a 0
            for j in range(i, n):
                if nums[j] == 1:
                    balance += 1
                else:
                    balance -= 1
                if balance == 0 and j - i + 1 > best:
                    best = j - i + 1
        return best
