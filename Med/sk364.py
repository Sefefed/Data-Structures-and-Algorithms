""" Here is the problem description for leetcode problem 364 exactly similar to the one found in leetcode main site.
Problem 364: Nested List Weight Sum II
You are given a nested list of integers nestedList. Each element is either an integer or a list whose elements may also be integers or other lists.
Each integer is weighted by its depth in the list. However, the weight is defined from bottom up, i.e., the leaf level integers have weight 1, and the root level integers have the largest weight.
Return the sum of each integer in nestedList multiplied by its weight.
Example 1:
Input: nestedList = [[1,1],2,[1,1]]
Output: 8
Explanation: Four 1's at depth 1, one 2 at depth 2.
Example 2:
Input: nestedList = [1,[4,[6]]]
Output: 17
Explanation: One 1 at depth 3, one 4 at depth 2, and one 6 at depth 1.
Constraints:
1 <= nestedList.length <= 50
-100 <= The values of the integers in the nested list is in the range [-100, 100].
"""
# here is the skeleton without implementation just like leetcode main site : Breadth first search here
from typing import List
class Solution(object):
    def depthSumInverse(self, nestedList):
       # we have the different levels to consider and we can assign a depth to each of them
       weighted = 0
       unweighted = 0
       level = nestedList
       while level:
           next_level = []
           for item in level:
               if item.isInteger():
                   unweighted += item.getInteger()
               else:
                   next_level.extend(item.getList())
           weighted += unweighted
           level = next_level
       return weighted      
    # This implementation is breadth first search algorithm which we can use to help us do any related problems





          
