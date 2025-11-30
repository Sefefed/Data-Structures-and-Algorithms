"""You’re given:
An integer length → you need to create an array of size length, initially filled with zeros.
A list of updates where each update is of the form [startIndex, endIndex, inc]. That means: add inc to every element in the array from startIndex to endIndex, inclusive.
After applying all updates, you should return the final modified array
"""
# we need to assume the optimized solution instead of the brute force here 
# because we can solve this problem in linear time complexity
from typing import List
class Solution:
    def getModifiedArray(self, length: int, updates: List[List[int]]) -> List[int]:
        diff = [0] * length
        for l, r, inc in updates:
            diff[l] += inc
            if r + 1 < length:
                diff[r] -= inc
        running = 0
        result = [0] * length
        for i in range(length):
            running += diff[i]
            result[i] = running 
        return result 
# here is the brute force equivalent for the above problem
from typing import List
class Solution:
    def getModifiedArray(self, length: int, updates: List[List[int]]) -> List[int]:
        result = [0] * length
        for l, r, inc in updates:
            for i in range(l, r + 1):
                result[i] += inc
        return result
    # but the above problem is not optimized we need to make sure that the result can be 
    # the one that can run in the linear time complexity