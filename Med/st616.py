""" Here is the problem description for leetCode problem 616: Add Bold Tag in String exactly similar to the one found in leetCode main site.
Given a string s and a list of strings words, you need to add a closed pair of bold tag <b> and </b> to wrap the substrings in s that exist in words. If two such substrings overlap, you need to wrap them together by only one pair of closed bold tag. Also, if two substrings wrapped by bold tags are consecutive, you need to combine them. 
Example 1:
Input:
s = "abcxyz123"
words = ["abc","123"]
Output: "<b>abc</b>xyz<b>123</b>"
Example 2:
Input:
s = "aaabbcc"
words = ["aaa","aab","bc"]
Output: "<b>aaabbc</b>c"
"""
from typing import List
class Solution:
    def addBoldTag(self, s: str, words: List[str]) -> str:
        n = len(s)
        bold = [False] * n
        # first we need to make each bold items true
        for w in words:
            start = s.find(w)
            while start != -1:
                for i in range(start, start + len(w)):
                    bold[i] = True
                start = s.find(w, start + 1)
        # now we can make a res array to insert the tags
        res = []      
        i = 0
        while i < n:
            if bold[i]:
                res.append("<b>")
                while i < n and bold[i]:
                    res.append(s[i])
                res.append("</b>")    
            else:
                res.append(s[i])  
                i += 1
        return "".join(res)          
                
            
            
            
            
            
            
                
            
            

