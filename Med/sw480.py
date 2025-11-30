""" Problem Statement for leetcode problem 480: Sliding Window Median
Given an array of integers nums, there is a sliding window of size k which is moving from the very left of the array to the very right. You can only see the k numbers in the window. Each time the sliding window moves right by one position. Your task is to return the median array for each window in the original array. Return the median array for each sliding window in the original array.
Example 1:
Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
Output: [1.00000,-1.00000,3.00000,5.00000,6.00000]
"""
from collections import deque()
from typing import List
class Solution:
    def medianSlidingWindow(self, nums: List[int], k: int) -> List[float]:
        window = deque()
        n = len(nums)
        result = []
        for i in range(k):
            window.append(nums[i])
        # here we need to have a helper function to help us get the median from the list of numbers
        def calc():
            window.sort()
            size = len(window)
            if size % 2 != 0:
                ind = (size // 2) + 1
                return window[ind]
            else:
                ind1 = size / 2
                ind2 = ind1 + 1
                return (window[ind1] + window[ind2]) / 2
        result.append(calc())   
        for i in range(k, n):
            window.append(nums[i])
            window.popleft()
            result.append(calc())

            