"""You’re given a binary array nums (only 0s and 1s).
You need to find the longest contiguous subarray where the number of 0’s and 1’s are equal.
"""
from typing import List
class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        count = 0
        seen = {0: -1}
        max_len = 0
        for i, num in enumerate(nums):
            count[i] += 1 if num == 1 else -1
            if count[i] in seen:
                max_len = max(max_len, i - seen[num])
            else:
                seen[num] = i
        return max_len            
