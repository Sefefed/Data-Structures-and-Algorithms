""" Here is the problem description for leetcode problem 370 exactly similar to the one found in leetcode main site.
Problem 370: Range Addition
You are given an integer length and an array updates where updates[i] = [startIdxi
, endIdxi, inci].
You have an array arr of length length with all zeros initially.
You have to apply all the updates to arr. After all the updates are applied, return the modified array.
Example 1:
Input: length = 5, updates = [[1,3,2],[2,4,3],[0,2,-2]]
Output: [-2,0,3,5,3]
Explanation: Initially, arr = [0,0,0,0,0].
After applying the first update [1,3,2], arr = [0,2,2,2,0].
After applying the second update [2,4,3], arr = [0,2,5,5,3].
After applying the third update [0,2,-2], arr = [-2,0,3,5,3].
Example 2:
Input: length = 10, updates = [[2,4,6],[5,6,8],[1,9,-4]]
Output: [0,-4,2,2,2,4,4,-4,-4,-4]
Explanation: Initially, arr = [0,0,0,0,0,0,0,0,0,0].
After applying the first update [2,4,6], arr = [0,0,6,6,6,0,0,0,0,0].
After applying the second update [5,6,8], arr = [0,0,6,6,6,8,8,0,0,0].
After applying the third update [1,9,-4], arr = [0,-4,2,2,2,4,4,-4,-4,-4].
Constraints:
1 <= length <= 10^5
1 <= updates.length <= 10^4
0 <= startIdxi <= endIdxi < length
-1000 <= inci <= 1000
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
from typing import List
class Solution:
    def getModifiedArray(self, length: int, updates: List[List[int]]) -> List[int]:
        """
        :type length: int
        :type updates: List[List[int]]
        :rtype: List[int]
        """
        n = length
        arr = [0] * n
        # first we can use naive approach so as to solve the problem/ brute force
        for start, end, val in updates:
            for i in range(start, end + 1):
                arr[i] += val
        # but this approach is something not optimized so we got to do something that can solve this problem in a better way optimized
        # difference array approach
        for start, end, val in updates:
             arr[start] += val
             # now we need to check if end + 1 is in bound
             if end + 1 < n:
                 arr[end + 1] -= 1
        # now we can use the prefix sum approach to sum up the entire list
        for i in range(1, n):
            arr[i] += arr[i - 1]        
        return arr    
                        
            
