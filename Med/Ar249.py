""" Problem description for leetCode problem 249: Group Shifted Strings
Given a string s, we can "shift" each of its letters to its successive letter, for example: "abc" -> "bcd". We can keep "shifting" which forms the sequence: "abc" -> "bcd" -> ... -> "xyz". Given a list of strings which contains only lowercase alphabets, group all strings that belong to the same shifting sequence. 
"""
from collections import defaultdict
class Solution:
    def groupStrings(self, strings):
       groups = defaultdict(list)
       for s in strings:
           key = []
           for c in s:
               key.append((ord(c) - ord(s[0]) + 26) % 26)
           groups[tuple(key)].append(s)   

       return list(groups.values())
    