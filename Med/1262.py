""" Here is the problem description for leetcode problem 1262 exactly similar to the one found in leetcode main site.
Problem 1262: Greatest Sum Divisible by Three
Given an array nums of integers, we need to find the maximum possible sum of elements of the array such that it is divisible by three.
Example 1:
Input: nums = [3,6,5,1,8]
Output: 18
Explanation: Pick numbers 3, 6, 1 and 8 their sum is 18 (maximum sum divisible by 3).
Example 2:
Input: nums = [4]
Output: 0
Explanation: Since 4 is not divisible by 3, do not pick any number.
Example 3:
Input: nums = [1,2,3,4,4]
Output: 12
Explanation: Pick numbers 1, 3, 4 and 4 their sum is 12 (maximum sum divisible by 3).
Constraints:
1 <= nums.length <= 4 * 10^4
1 <= nums[i] <= 10^4
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
from typing import List
class Solution:
    def maxSumDivThree(self, nums: List[int]) -> int:
        nums.sort()
        total = sum(nums)
        if total % 3 == 0:
            return total 
        mod1 = [x for x in nums if x % 3 == 1]
        mod2 = [x for x in nums if x % 3 == 2]
        ans = 0
        if total % 3 == 1:
            remove1 = mod1[0] if mod1 else float('inf')
            remove2 = sum(mod2[:2]) if len(mod2) >= 2 else float('inf')
            ans = total - min(remove1, remove2)
        else:
            remove1 = mod2[0] if mod2 else float('inf')
            remove2 = sum(mod1[:2]) if len(mod1) >= 2 else float('inf')
            ans = total - min(remove1, remove2)
        return ans    
    