"""Given an array of integers heights representing the histogram's bar height where the width of each bar is 1, return the area of the largest rectangle in the histogram.
"""
class Solution(object):
    def largestRectangleArea(self, heights):
        """
        :type heights: List[int]
        :rtype: int
        """
        events = Counter()
    count = Counter(nums)

    # Step 1: Mark range boundaries for each number
    for x in nums:
        events[x - k] += 1      # range starts
        events[x + k + 1] -= 1  # range ends

    # Step 2: Sort event points
    sorted_points = sorted(events.keys())

    # Step 3: Sweep line — calculate how many intervals cover each point
    reachable = {}
    cur = 0
    for x in sorted_points:
        cur += events[x]
        reachable[x] = cur

    # Step 4: Compute maximum possible frequency
    max_freq = 0
    cur_cover = 0
    keys = sorted(reachable.keys())

    for x in keys:
        cur_cover = reachable[x]
        already_same = count[x]
        # frequency is limited by both reachable and allowed operations
        max_freq = max(max_freq, min(cur_cover, already_same + numOperations))

    return max_freq
