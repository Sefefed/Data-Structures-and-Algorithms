""" Here is the problem description for leetcode problem 325 exactly similar to the one found in leetcode main site.
Problem 325: Maximum Size Subarray Sum Equals k
Given an array nums and a target value k, find the maximum length of a subarray that sums to k. If there isn't one, return 0 instead.
Note:
The sum of the entire nums array is guaranteed to fit within the 32-bit signed integer range.
Example 1:
Input: nums = [1,-1,5,-2,3], k = 3
Output: 4
Explanation: The subarray [1,-1,5,-2] sums to 3 and is the longest.
Example 2:
Input: nums = [-2,-1,2,1], k = 1
Output: 2 
Explanation: The subarray [-1,2] sums to 1 and is the longest.
Constraints:
1 <= nums.length <= 20,000
-100,000 <= nums[i] <= 100,000
-10^9 <= k <= 10^9
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
class Solution(object):
    def maxSubArrayLen(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        prefix_sum = 0
        seen = {0: -1} # to keep track of the earliest index the running prefix sum would appear
        max_len = 0
        # loop to keep track of the running prefix sum
        for i in range(len(nums)):
            prefix_sum += nums[i]
            # check if prefix_sum - k is found in seen so far
            if prefix_sum - k in seen:
                max_len = max(max_len, i - seen[prefix_sum - k])
            # if prefix_sum is not there in seen we need to add to seen to keep it in track
            if prefix_sum not in seen:
                seen[prefix_sum] = i
        return max_len        


               