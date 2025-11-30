""" Here is the problem description for leetcode problem 252: Meeting Rooms.
Given an array of meeting time intervals consisting of start and end times
[[s1,e1],[s2,e2],...] (si < ei), determine if a person could attend all meetings.
Example 1:
Input: [[0,30],[5,10],[15,20]]
Output: false
Example 2:
Input: [[7,10],[2,4]]
Output: true
"""
# Here is the skeleton of the code without any implementation.
from typing import List
class Solution:
    def canAttendMeetings(self, intervals: List[List[int]]) -> bool:
        # First we are expected to sort the list to help us compare them after that
        intervals.sort()
        # now we need to compare the current starting interval with the previos last interval and check if no overlap will occur
        for i in range(1, len(intervals)):
            if intervals[i][0] < intervals[i-1][1]:
                return False
        return False    

        