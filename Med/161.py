"""Given two strings s and t, return True if they are exactly one edit distance apart, otherwise return False.
"""
class Solution:
    def isOneEditDistance(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        if abs(m - n) > 1:
            return False
        if m > n:
            self.isOneEditDistance(t, s)
        for i in range(m):
            if s[i] != t[i]:
                if m == n:
                   return s[i + 1:] == t[i + 1:]
                else:
                   return s[i:] == t[i + 1:]
        return  m + 1 == n       