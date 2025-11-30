""" Here is the problem description for leetcode problem 157 exactly similar to the one found in leetcode main site.
Problem 157: Read N Characters Given Read4
Given a file and assume that you can only read the file using a given method read4, which reads 4 characters at a time from the file. The method read4 has the following signature:
    def read4(buf4: List[str]) -> int:  
    buf4: Destination buffer (List[str]) to store the characters read from file
    Returns: The number of actual characters read (int)
The API read4 reads 4 characters at a time from the file. The return value is the actual number of characters read. For example, it returns 3 if there are only 3 characters left in the file.
By using the read4 API, implement a method read that reads n characters from the file and stores them in the buffer buf. The method read has the following signature:
    def read(buf: List[str], n: int) -> int:
    buf: Destination buffer (List[str]) to store the characters read from file
    n: Maximum number of characters to read (int)
    Returns: The number of actual characters read (int)
Note:
The read function may be called multiple times.
Example 1:
Input: file = "abc", n = 4
Output: 3
Explanation: The actual number of characters read is 3, which is "abc".
Example 2:
Input: file = "abcde", n = 5
Output: 5
Explanation: The actual number of characters read is 5, which is "abcde".
Example 3:
Input: file = "abcdABCD1234", n = 12
Output: 12
Explanation: The actual number of characters read is 12, which is "abcdABCD1234".
Constraints:
1 <= file.length <= 1000
1 <= n <= 1000
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
from typing import List
class Solution:
    def read(self, buf: List[str], n: int) -> int:
        """
        :type buf: List[str]
        :type n: int
        :rtype: int
        """
        total = 0
        # temp for the input buffer
        temp = [""] * 4
        while total < n:
            count = buf4(temp)
            if count == 0:
                break
            
            for i in range(len(count)):
                if total == n:
                    return total
                buf[total] = temp[i]
                total += 1
        return total        
                    
            
