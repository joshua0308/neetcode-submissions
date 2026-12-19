"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # time range 0 - 1mil
        # what if there are no intervals? return true
        # sort the intervals
        # compare interval pairs
        # if end time of first > start time of second, return false

        if not intervals:
            return True

        # n log n
        intervals.sort(key=lambda i: i.start)

        # n
        for i in range(1, len(intervals)):
            prevEnd = intervals[i-1].end
            start = intervals[i].start

            if prevEnd > start:
                return False
        
        return True

