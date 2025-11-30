""" Problem Statement: for leetCode problem 159: exactly similar to the one found in leetcode main page here: Longest Substring with At Most Two Distinct Characters
Given a string s, find the length of the longest substring t that contains at most 2 distinct characters.
Example 1:
Input: "eceba"
Output: 5
Explanation: The longest substring is "eceba", which contains at most 2 distinct characters.
Example 2:
Input: "ccaabbb"
Output: 5
Explanation: The longest substring is "aabbb", which contains at most 2 distinct characters.
Constraints:
1 <= s.length <= 10^5 
s consists of English letters, Chinese characters, digits, and symbols.
"""
from collections import defaultdict
class Solution:
    def lengthOfLongestSubstringTwoDistinct(self, s: str) -> int:
      count = defaultdict(int)
      left = 0
      max_len = 0
      for right in range(len(s)):
         count[s[right]] += 1
         while len(count) > 2:
            count[s[left]] -= 1
            if count[s[left]] == 0:
               del count[s[left]]
            left += 1
         max_len = max(max_len, right - left + 1)
      return max_len         
# Here is another practical implementation for it
from collections import defaultdict
class Solution:
    def lengthOfLongestSubstringTwoDistinct(self, s: str) -> int:
       count = defaultdict(int)
       left = 0
       max_len = 0
       for right in range(len(s)):
          count[s[right]] += 1
          while len(count) > 2:
             count[s[left]] -= 1
             if count[s[left]] == 0:
                del count[s[left]]
             left += 1
          max_len = max(max_len, right - left + 1)
       return max_len  



