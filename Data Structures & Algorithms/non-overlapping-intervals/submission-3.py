class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda i: i[0])
        last_end = -float('inf')
        remove = 0
        for interval in intervals:
            if interval[0] < last_end:
                last_end = min(last_end, interval[1])
                remove += 1
            else:
                last_end = interval[1]
        return remove


          