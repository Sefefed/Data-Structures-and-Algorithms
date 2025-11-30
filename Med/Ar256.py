""" Here is a problem description for leetcode problem 256 exactly similar to the one found in leetcode main site.
Problem 256: Paint House
There are a row of n houses, each house can be painted with one of the three colors: red, blue or green. The cost of painting each house with a certain color is different. You have to paint all the houses such that no two adjacent houses have the same color. The cost of painting each house with a certain color is represented by a n x 3 cost matrix costs.
For example, costs[0][0] is the cost of painting house 0 with color red; costs[1][2] is the cost of painting house 1 with color green, and so on... Find the minimum cost to paint all houses.
Example 1:
Input: costs = [[17,2,17],[16,16,5],[14,3,19]]
Output: 10
Explanation: Paint house 0 into blue, paint house 1 into green, paint house 2 into blue. Minimum cost: 2 + 5 + 3 = 10.
Example 2:
Input: costs = [[7,6,2]]
Output: 2
Explanation: Paint house 0 into green. Minimum cost: 2.
Constraints:
1 <= costs.length <= 100
costs[i].length == 3
1 <= costs[i][j] <= 200
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
from typing import List
class Solution:
    def minCost(self, costs: List[List[int]]) -> int:
        """
        :type costs: List[List[int]]
        :rtype: int
        """
        # Here we can use dynamic programming to solve this
        if not costs:
            return 0
        for i in range(1, len(costs)):
            costs[i][0] += min(costs[i-1][1], costs[i-1][2])
            costs[i][1] += min(costs[i-1][0], costs[i-1][2])
            costs[i][2] += min(costs[i-1][0], costs[i-1][1])
        return min(costs[-1])    
    # we are keeping track of the costs for each color so far and finally we can get the minimum costs needed