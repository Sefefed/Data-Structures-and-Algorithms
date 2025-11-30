""" Here is the problem description for leetcode problem 277 exactly similar to the one found in leetcode main site.
Problem 277: Find the Celebrity
Suppose you are at a party with n people (labeled from 0 to n - 1) and among them, there may exist one celebrity. The definition of a celebrity is that all the other n - 1 people know him/her but he/she does not know any of them.
You are given a helper function bool knows(a, b) which tells you whether person a knows person b. Implement a function int findCelebrity(n). There will be exactly one celebrity if he/she is in the party. Return the celebrity's label if there is a celebrity in the party. If there is no celebrity, return -1.
Example 1:
Input: graph = [[1,1,0],[0,1,0],[1,1,1]]
Output: 1
Example 2:
Input: graph = [[1,0,1],[1,1,0],[0,1,1]]
Output: -1
Constraints:
2 <= n <= 100
graph[i][j] is 0 or 1.  
graph[i][i] == 1
The function knows(a, b) will always return consistent results.
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
def knows(a: int, b: int) -> bool:
    # This is a placeholder for the actual implementation of knows API.
    pass
class Solution:
    def findCelebrity(self, n: int) -> int:
        candidate = 0
        # first we need to get the possible candidate that can be the celebrity
        for i in range(n):
            if knows(candidate, i):
                candidate = i
        # now we are expected to check whether the candidate follows all the rules specified for a possible celebrity
        for i in range(n):
            if i == candidate:
                continue
            if knows(candidate, i) or not knows(i, candidate):
                return -1

        return candidate     
        
        
