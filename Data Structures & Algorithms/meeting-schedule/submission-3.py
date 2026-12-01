"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals = [(i.start, i.end) for i in intervals]
        intervals.sort()


        for i in range(1, len(intervals)):
            prev = intervals[i-1]
            interval = intervals[i]
            if interval[0] < prev[1]:
                return False
        

        return True