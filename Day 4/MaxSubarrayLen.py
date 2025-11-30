"""
Find the maximum length of a subarray whose sum equals k.
"""
class Solution(object):
    def maxSubArrayLen(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        # Input: nums = [1,-1,5,-2,3], k = 3
        # Output: 4
        # Explanation: The subarray [1,-1,5,-2] sums to 3 and is the longest.
        # Algorithms:
        # 1. use a dictionary to keep track of the cumulative sum and its earliest index
        # 2. iterate through the array and compute the cumulative sum
        # 3. check if (cumulative sum - k) exists in the dictionary
        # 4. if exists, update the max length
        # 5. if cumulative sum not in dictionary, add it with its index
        prefix_sum = 0
        prefix_map = {0: -1} # we use this for subarrays starting from the index 0
        max_len = 0
        for i, num in enumerate(nums):
            prefix_sum += num
            if prefix_sum - k in prefix_map:
                max_len = max(max_len, i - prefix_map[prefix_sum - k])
            if prefix_sum not in prefix_map:
                prefix_map[prefix_sum] = i
        return max_len          

