"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if len(intervals) == 0: return True
        intervals = [(i.start, i.end) for i in intervals]
        intervals.sort()

        prev = intervals[0]

        for i in range(1, len(intervals)):
            if prev[1] > intervals[i][0]:
                return False
            prev = intervals[i]

        return True