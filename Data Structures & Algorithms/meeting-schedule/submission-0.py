"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if len(intervals) < 2:
            return True
        intervals = [(i.start, i.end) for i in intervals]
        intervals.sort()


        for i in range(1, len(intervals)):
            interval = intervals[i]
            prevStart, prevEnd = intervals[i-1]
            start, end = interval
            if prevEnd > start:
                return False

        return True