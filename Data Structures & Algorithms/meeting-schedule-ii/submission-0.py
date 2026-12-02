"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starts = []
        ends = []
        res = 0
        for interval in intervals:
            starts.append(interval.start)
            ends.append(interval.end)
        starts.sort()
        ends.sort()
        start, end, count = 0, 0, 0
        while start < len(starts):
            if starts[start] < ends[end]:
                start += 1
                count += 1
            else: 
                end += 1
                count -= 1
            res = max(res, count)
        return res
