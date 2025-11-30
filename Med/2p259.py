""" Here is the problem description for leetcode problem 259 exactly similar to the one found in leetcode main site.
Problem 259: 3Sum Smaller
Given an array of n integers nums and a target, find the number of index triplets i, j, k with 0 <= i < j < k < n that satisfy the condition nums[i] + nums[j] + nums[k] < target.
Example 1:
Input: nums = [-2,0,1,3], target = 2
Output: 2 
Explanation: Because there are two triplets which sums are less than 2:
[-2,0,1]
[-2,0,3]
Example 2:
Input: nums = [], target = 0
Output: 0
Example 3:
Input: nums = [0], target = 0
Output: 0
Constraints:
3 <= nums.length <= 300

"""
# here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
from typing import List
class Solution:
    def threeSumSmaller(self, nums: List[int], target: int) -> int:
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        nums.sort()
        count = 0
        n = len(nums)
        for i in range(n - 2):
            left = i + 1
            right = n - 1

            while left < right:
                if nums[left] + nums[right] + nums[i] < target:
                    count += right - left
                    left += 1
                else:
                    right -= 1
                      
        return count