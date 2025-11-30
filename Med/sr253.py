"""Here is the problem description for leetcode problem 253 exactly similar to the one found in leetcode main site.
Problem 253: Meeting Rooms II
Given an array of meeting time intervals consisting of start and end times [[s1,e1],[ 
s2,e2],...] (si < ei), find the minimum number of conference rooms required.
Example 1:
Input: [[0,30],[5,10],[15,20]]
Output: 2
Example 2:
Input: [[7,10],[2,4]]
Output: 1

Constraints:
1 <= intervals.length <= 10^4
0 <= start < end <= 10^6
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
from typing import List
class Solution:
    def minMeetingRooms(self, intervals):
        starts = sorted([i[0] for i in intervals])
        ends = sorted([i[1] for i in intervals])
        
        rooms = 0
        max_rooms = 0
        i = j = 0
        
        while i < len(starts):
            if starts[i] < ends[j]:
                rooms += 1
                max_rooms = max(max_rooms, rooms)
                i += 1
            else:
                rooms -= 1
                j += 1
        
        return max_rooms
      