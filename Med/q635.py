"""
Full Problem description from LeetCode page here:
Design a log storage system to store logs with timestamps, and retrieve them based on time ranges and granularities.
You need to implement the LogSystem class:
- LogSystem() Initializes the log storage system.
- void put(int id, string timestamp) Stores the log with the given id and timestamp.
- List<Integer> retrieve(string start, string end, string granularity) Returns the ids of logs whose timestamps are within the range from start to end (inclusive) at the specified granularity.
.The timestamp is in the format "YYYY:MM:DD:HH:MM:SS", and the granularity can be one of the following: "Year", "Month", "Day", "Hour", "Minute", "Second".
.Example:
Input
["LogSystem", "put", "put", "put", "retrieve", "retrieve"]
[[], [1, "2017:01:01:23:59:59"], [2, "2017:01:01:22:59:59"], [3, "2016:01:01:00:00:00"], ["2016:01:01:01:01:01", "2017:01:01:23:00:00", "Year"], ["2016:01:01:01:01:01", "2017:01:01:23:00:00", "Hour"]]
Output
[null, null, null, null, [1, 2, 3], [2, 1]]
"""
# here I want you to give me the skeleton of the code only without any implementation
# YYYY:MM:DD:HH:MM:SS
from typing import List
class LogSystem:

    def __init__(self):
        self.logs = []
        self.gra_to_index = {
            "Year": 4,
            "Month": 7,
            "Day" : 10,
            "Hour": 13, 
            "Minute": 16,
            "Second": 19
        }

    def put(self, id: str, timestamp: str) -> None:
        self.logs.append((timestamp, id))
    def retrieve(self, start: str, end: str, granularity: str) -> List[str]:
        idx = self.gra_to_index[granularity]
        start, end = start[:idx], end[:idx]
        res = []
        for t, i in self.logs:
            if start <= t[:idx] <= end:
                res.append(i)
        return res        