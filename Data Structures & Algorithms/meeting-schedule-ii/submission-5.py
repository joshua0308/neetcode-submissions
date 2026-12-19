"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # sort the intervals
        # compare prevEnd and curStart
        # if prevEnd > curStart, it is overlapping
        # increment day count
        # set prevEnd to max(prevEnd, curEnd)
        # else, reset prevEnd and day count

        # [(0,40),(5,10),(15,20)]
        # start [ 0,  5, 15]
        # end   [10, 20, 40]
        if not intervals:
            return 0
        
        start = [i.start for i in intervals]
        end = [i.end for i in intervals]
        start.sort()
        end.sort()

        s = 0
        e = 0
        count = 0
        while s < len(start):
            # if start time < end time, increment start and increment count
            # if start time > end time, increment start and increment end
            if start[s] < end[e]:
                s += 1
                count += 1
            else:
                s += 1
                e += 1

        return count

        