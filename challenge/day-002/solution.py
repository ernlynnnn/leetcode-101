# Day 2 - 217. Contains Duplicate (hash set, O(n) time, O(n) space)
class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """

        num_set = set()

        for num in nums:
            if num in num_set:
                return True

            num_set.add(num)
        return False
