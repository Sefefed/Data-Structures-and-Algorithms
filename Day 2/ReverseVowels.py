"""
Given a string s, reverse only all the vowels in the string and return it.
The vowels are 'a', 'e', 'i', 'o', and 'u', and they can appear in both lower and upper cases, more than once.
"""
class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        vowels = set('aeiouAEIOU')
        chars = list(s)
        left, right = 0, len(chars) - 1
        while left < right:
            while chars[left] not in vowels and left < right:
                left += 1
            while chars[right] not in vowels and left < right:
                right -= 1
            if left < right:
                chars[left], chars[right] = chars[right], chars[left]    
                left += 1
                right -= 1
        return ''.join(chars)