"""You’re given:
A string s
An integer k
You must find the length of the longest substring that contains at most k distinct characters.
"""
from typing import List
from collections import defaultdict
class Solution:
    def lengthOfLongestSubstringKDistinct(self, s: str, k: int) -> int:
        count = defaultdict(int)
        left = 0
        max_len = 0
        for right in range(len(s)):
            count[s[right]] += 1
            while len(count) > k:
                count[s[left]] -= 1
                if count[s[left]] == 0:
                    del count[s[left]]
                left += 1
        max_len = max(max_len, right - left + 1)            
        return max_len