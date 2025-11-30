""" Here is the problem description for leetcode problem 259 exactly similar to the one found in leetcode main site.
Problem 259: 3Sum Smaller
Given an array of n integers nums and a target, find the number of index triplets i, j, k with 0 <= i < j < k < n that satisfy the condition nums[i] + nums[j] + nums[k] < target.
Example 1:
Input: nums = [-2,0,1,3], target = 2
Output: 2
Explanation: Because there are two triplets which sums are less than 2: [-2,0,1] and [-2,0,3].
Example 2:
Input: nums = [], target = 0
Output: 0
Example 3:
Input: nums = [0], target = 0
Output: 0
Constraints:
3 <= nums.length <= 3500
-10^5 <= nums[i] <= 10^5
-10^5 <= target <= 10^5
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
from collections import List
class Solution:
    def threeSumSmaller(self, nums: List[int], target: int) -> int:
        # we have to sort first and then we can use two pointer to help us compare each and every part of the member of the nums list
        nums.sort()
        count = 0
        n = len(nums)

        for i in range(n-2):
            l, r = i + 1, n - 1
            while l < r:
                sum = nums[i] + nums[l] + nums[r]
                if sum < target:
                    count += r - l
                    l += 1
                else:
                    r -= 1
        return count           
            
        
        