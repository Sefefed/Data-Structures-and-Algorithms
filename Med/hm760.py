""" Here is problem description for leetCode problem 760 Exactly similar to the one found in leetCode main site.
Problem Summary

You’re given two integer arrays: A and B. 
Leetcode
B is an anagram of A, meaning B contains exactly the same elements as A, just in a different order. 
ttzztt.gitbooks.io
You need to return an index mapping array P, where P[i] = j means the i-th element in A appears at index j in B. 
leetcodee.com
Duplicate values may appear in the arrays. If there are multiple valid answers, any one is fine
"""
from collections import defaultdict
class Solution:
    def anagramMappings(self, A, B):
        value_to_indices = defaultdict(list)
        for i, val in enumerate(B):
            value_to_indices[val].append(i)
        # we can make the result array to put the corresponding index in the result 
        result = []
        for value in A:
            idx = value_to_indices[value].pop()
            result.append(idx)
        return result
