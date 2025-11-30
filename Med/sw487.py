""" Here is the problem description for leetcode problem 487 exactly similar to the one found in leetcode main site.
Problem 487: Max Consecutive Ones II
Given a binary array, find the maximum number of consecutive 1s in this array if you can flip at most one 0.
Example 1:
Input: [1,0,1,1,0]
Output: 4
Explanation: Flip the first zero will get the the maximum number of consecutive 1s. After flipping, the maximum number of consecutive 1s is 4.
Note:
The input array will only contain 0 and 1.
The length of input array is a positive integer and will not exceed 10,000
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max_count = 0
        zero_count = 0
        left = 0
        for right in range(len(nums)):
           if nums[right] == 0:
               zero_count += 1
           while zero_count > 1:
               if nums[left] == 0:
                   zero_count -= 1
               left += 1
           max_count = max(max_count, right - left + 1)
        return max_count