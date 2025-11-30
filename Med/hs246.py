""" Here is the problem description for leetcode problem 246 exactly similar to the one found in leetcode main site.
Problem 246: Strobogrammatic Number
A strobogrammatic number is a number that looks the same when rotated 180 degrees (looked at upside down).
Write a function to determine if a number is strobogrammatic. The number is represented as a string.
Example 1:
Input: "69"
Output: true
Example 2:
Input: "88"
Output: true
Example 3:
Input: "962"
Output: false
Constraints:
1 <= num.length <= 50 
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
class Solution:
    def isStrobogrammatic(self, num: str) -> bool:
        """
        :type num: str
        :rtype: bool
        """
        pairs = {
            '0': '0',
            '1': '1',
            '6': '9',
            '8': '8',
            '9': '6'
        }
        left, right = 0, len(num) - 1
        while left <= right:
            if num[left] not in pairs or pairs[num[left]] != num[right]:
                return False

        return True    
        