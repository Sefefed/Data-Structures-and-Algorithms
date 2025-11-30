""" Here is the problem description for leetcode problem 253 exactly similar to the one found in leetcode main site.
Problem 253: Meeting Rooms II
Given an array of meeting time intervals consisting of start and end times [[s1,e1],[s2,e2],...] (si < ei), find the minimum number of conference rooms required.
Example 1:
Input: intervals = [[0,30],[5,10],[15,20]]
Output: 2, because at time 5
Example 2:
Input: intervals = [[7,10],[2,4]]
Output: 1
Constraints:
0 <= intervals.length <= 10^4
0 <= starti < endi <= 10^6
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
# Help me remve all the comments and implement the code only in the funciton 
class Solution(object):
    def minMeetingRooms(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: int
        """
        if not intervals:
            return 0
        intervals.sort(key=lambda x: x[0])
        end_list = []
        for interval in intervals:
            start, end = interval
            if end_list and start >= end_list[0]:
                end_list.pop(0)
            end_list.append(end)
            end_list.sort()
        return len(end_list)

        