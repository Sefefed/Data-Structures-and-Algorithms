""" Here is a problem description for leetcode problem 683 exactly similar to the one found in leetcode main site.
Problem 683: K Empty Slots
You have N bulbs in a row numbered from 1 to N. Initially, all the bulbs
are turned off. We turn on exactly one bulb every day until all bulbs are on after N days. You are given an array bulbs of length N where bulbs[i] = x means that on the (i+1)th day, we turn on the bulb at position x (1-indexed).
Given an integer k, find out the minimum day number such that there exists two turned on bulbs that have exactly k bulbs between them that are all turned off. If there isn't such day, return -1.
Example 1:
Input: bulbs = [1,3,2], k = 1
Output: 2
Explanation: On the second day, the first and third bulb are turned on with one bulb between them that is off.
Example 2:
Input: bulbs = [1,2,3], k = 1
Output: -1
Explanation: There is no day such that there are two on bulbs with one off bulb between them.
Constraints:
1 <= bulbs.length <= 2 * 10^4
1 <= bulbs[i] <= bulbs.length
bulbs is a permutation of numbers from 1 to bulbs.length.
0 <= k < bulbs.length
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
from typing import List
class Solution:
    def kEmptySlots(self, bulbs: List[int], k: int) -> int:
        """
        :type bulbs: List[int]
        :type k: int
        :rtype: int
        """
        n = len(bulbs)
        days = [0] * n
        for day, pos in enumerate(bulbs):
            days[pos - 1] = day + 1
        result = float('inf')    
        left = 0
        right = k + 1

        # now we need to check for every window that might still be valid for the condition given
        while right < n:
            valid = True

            for i in range(left + 1, right):
                # check if there is one that can invalidate the condition
                if days[i] < max(days[left], days[right]):
                    left = i
                    right = left + k + 1
                    valid = False
                    break

            if valid:
                  result = min(result, max(days[left], days[right]))  
                  left = right
                  right = left + k + 1

        return -1 if result == float('inf') else result         