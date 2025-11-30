"""You’re given a character array s (not a string).
You need to reverse the order of the words in-place — that is, modify the array itself without using extra space for another array.

Each word is separated by a single space ' '.
"""
from typing import List
class Solution:
    def reverseWords(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        # Input:  s = ["t","h","e"," ","s","k","y"," ","i","s"," ","b","l","u","e"]
        # Output: ["b","l","u","e"," ","i","s"," ","s","k","y"," ","t","h","e"]
        def reverse(l, r):
            while l < r:
                s[l], s[r] = s[r], s[l]
                l += 1
                r -= 1
        # reverse the entire array
        reverse(0, len(s) - 1)
        start = 0
        for i in range(len(s) + 1):
            if s[i] == ' ' or i == len(s):
                # we need to reverse it
                reverse(start, i - 1)
                start = i + 1
 



      