# Day 5 - 238. Product of Array Except Self (rebuild left/right slices for every i, O(n^2) time, O(n) space)
class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        left = []
        right = []
        answer = []

        for i in range(len(nums)):
            left = nums[:i]
            right = nums[i+1:]

            left_prod = 1
            for x in left:
                left_prod *= x

            right_prod = 1
            for x in right:
                right_prod *= x

            answer.append(left_prod * right_prod)

        return answer
