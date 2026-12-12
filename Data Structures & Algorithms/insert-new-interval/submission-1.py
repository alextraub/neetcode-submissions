class Solution:

    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []

        for i in range(len(intervals)):
            start, end = newInterval
            i_start, i_end = intervals[i]

            if i_start > end:
                res.append(newInterval)
                return res + intervals[i:]
            elif start > i_end:
                res.append(intervals[i])
            else:
                newInterval = [
                    min(start, i_start),
                    max(end, i_end)
                ]
        
        return res + [newInterval]


        
        
        
