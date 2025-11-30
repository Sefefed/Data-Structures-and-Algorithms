""" Here is the problem description for leetcode problem 484 exactly similar to the one found in leetcode main site.
Problem 484: Find Permutation
By now, you are given a secret signature consisting of character 'D' and 'I'.
'D' represents a decreasing relationship between two numbers, 'I' represents an increasing relationship between two numbers. And our secret signature was constructed by a special integer array, which contains uniquely all the different integers from 1 to n (n is the length of the secret signature plus 1). For example, the secret signature "DI" can be constructed by array [2,1,3] or [3,1,2], but can't be constructed by array [3,2,4] or [2,1,3,4], which are both illegal constructing special integer arrays.
Given a secret signature, reconstruct the smallest permutation array that can generate this signature.
Example 1:
Input: "I"
Output: [1,2]
Example 2:
Input: "DI"
Output: [2,1,3]
Note:
1 <= signature.length <= 10^5
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
from typing import List
class Solution:
    def findPermutation(self, s: str) -> List[int]:
        