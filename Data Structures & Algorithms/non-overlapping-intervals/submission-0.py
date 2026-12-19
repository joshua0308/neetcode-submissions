class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # [[1, 2], [1, 4], [2, 4]]
        # sort the intervals
        intervals.sort()

        # start from second interval
        # compare the previous interval and the current interval
        # if prev and current overlaps, we need to remove one
        # we keep the one that has a lower end value
        count = 0
        prevEnd = intervals[0][1]

        for start, end in intervals[1:]:
            if start >= prevEnd:
                prevEnd = end
            else:
                count += 1
                prevEnd = min(end, prevEnd)
        
        return count

