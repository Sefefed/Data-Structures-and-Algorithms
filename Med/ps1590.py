""" Here is the problem description for leetcode problem 1590 exactly similar to the one found in leetcode main site.
Problem 1590: Make Sum Divisible by P
Given an array of positive integers nums, remove the smallest subarray (possibly empty) such that
the sum of the remaining elements is divisible by p. It is not allowed to remove the whole array.
Return the length of the smallest subarray that you need to remove, or -1 if it's impossible.
Example 1:
Input: nums = [3,1,4,2], p = 6
Output: 1
Explanation: The sum of the elements in nums is 10, which is not divisible by 6.
You can remove the subarray [4], and the sum of the remaining elements is 6, which is divisible by 6.
Example 2:
Input: nums = [6,3,5,2], p = 9
Output: 2
Explanation: The sum of the elements in nums is 16, which is not divisible by 9.
You can remove the subarray [5,2], and the sum of the remaining elements is 9, which is divisible by 9.
Example 3:
Input: nums = [1,2,3], p = 3
Output: 0
Explanation: The sum of the elements in nums is 6, which is divisible by 3.
Constraints:
1 <= nums.length <= 10^5
1 <= nums[i] <= 10^9
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
# Help me write the comment with each of the implementation line which you think is necessary to understand the code
class Solution:
    def minSubarray(self, nums: list[int], p: int) -> int:
        # This mathematical equation will help us get the answer easily just consider the math part first and then we will get an insight on how to solve the problem easily
        # prefix_mod[i] = (nums[0] + nums[1] + … + nums[i]) % p
        # prefix_mod[j] == (prefix_mod[i] - total_mod) % p
        # we need to calculate the total mod first
        total_mod = sum(nums) % p
        # if the total mod is 0, there is nothing to remove
        if total_mod == 0:
            return 0
        # now we need to initialize the dictionary to keep track of the index of each prefix mod 
        prefix_mod_index = {0: -1}
        # we need to have the running prefix mod
        current_mod = 0
        min_length = len(nums)
        for i, num in enumerate(nums):
            current_mod = (current_mod + num) % p
            
