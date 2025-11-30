""" Here is the problem description for leetcode problem 159 exactly similar to the one found in leetcode main site.
Problem 159: Longest Substring with At Most Two Distinct Characters
Given a string s, find the length of the longest substring t that contains at most 2 distinct characters.
Example 1:
Input: "eceba"
Output: 3
Explanation: t is "ece" which its length is 3.
Example 2:
Input: "ccaabbb"
Output: 5
Explanation: t is "aabbb" which its length is 5.
Constraints:
1 <= s.length <= 10^5
s consists of English letters.
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
from collections import defaultdict
class Solution:
    def lengthOfLongestSubstringTwoDistinct(self, s: str) -> int:
        """
        :type s: str
        :rtype: int
        """
        char_to_count = defaultdict(int)
        left = 0
        max_len = 0

        for right in range(len(s)):
            char_to_count[s[right]] += 1

            while len(char_to_count) > 2:
                char_to_count[s[left]] -= 1
                if char_to_count[s[left]] == 0:
                    del char_to_count[s[left]]

                left += 1
            max_len = max(max_len, right - left + 1)    

        return max_len    