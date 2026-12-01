"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        times = []

        for t in intervals:
            times.append((t.start, 1))
            times.append((t.end, -1))
        
        times.sort(key=lambda x: (x[0], x[1]))

        maxCount = count = 0
        for t in times:
            count += t[1]
            maxCount = max(maxCount, count)

        return maxCount