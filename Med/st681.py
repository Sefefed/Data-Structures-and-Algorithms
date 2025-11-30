""" Here is the problem description for leetcode problem 681 exactly similar to the one found in leetcode main site.
Problem 681: Next Closest Time
Given a time represented in the format "HH:MM", form the next closest time by reusing the current digits. There is no limit on how many times a digit can be reused.
You may assume the given input string is always valid. For example, "01:34", "12:09" are all valid. "1:34", "12:9" are all invalid.
Example 1:
Input: "19:34"
Output: "19:39"
Explanation: The next closest time choosing from digits 1, 9, 3, 4 is 19:39, which occurs 5 minutes later.  It is not 19:33, because this occurs 23 hours and 59 minutes later.
Example 2:
Input: "23:59"
Output: "22:22"
Explanation: The next closest time choosing from digits 2, 3, 5, 9 is 22:22. It may be assumed that the next closest time is always possible.
Constraints:
The input string is in the format "HH:MM".
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
class Solution:
    def nextClosestTime(self, time: str) -> str:
        """
        :type time: str
        :rtype: str
        """
        # Here we can use a set to keep track of the digits available to us
        digits = set(time.replace(":", ""))

        cur_h = int(time[:2])
        cur_m = int(time[3:])
        cur_total = cur_h * 60 + cur_m


        best_diff = 24 * 60
        best_time = None
        for h1 in digits:
            for h2 in digits:
                hour = int(h1 + h2)
                if hour > 23:
                    continue
                for m1 in digits:
                    for m2 in digits:
                        minute = int(m1 + m2)
                        if minute > 59:
                            continue
                        total = hour * 60
                        diff = (total - cur_total) % (24 * 60)

                        if 0 < diff < best_diff:
                            best_diff = diff
                            best_time = f"{h1}{h2}:{m1}{m2}"
        return best_time                        
