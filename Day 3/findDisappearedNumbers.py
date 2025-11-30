"""Given an array nums of n integers where nums[i] is in the range [1, n], return an array of all the integers in the range [1, n] that do not appear in nums.
"""
class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        # Input: nums = [4,3,2,7,8,2,3,1]
        # Output: [5,6]
        for num in nums:
            index = abs(num) - 1
            if nums[index] > 0:
                nums[index] = -nums[index]
        result = []        
        for i in range(len(nums)):
            if nums[i] > 0:
                result.append(i + 1)
        return result