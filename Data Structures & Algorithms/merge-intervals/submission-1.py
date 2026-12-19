class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda i:i[0])
        print(intervals)
        res = [intervals[0]]

        for interval in intervals:
            start, end = interval
            resEnd = res[-1][1]

            if start <= resEnd:
                res[-1][1] = max(resEnd, end)
            else:
                res.append(interval)


        return res

    def mergeFirstTry(self, intervals: List[List[int]]) -> List[List[int]]:
        # sort intervals by start
        # time: n log n
        intervals.sort(key=lambda x: x[0])
        # print(intervals)
        i = 0
        cur = intervals[0]
        res = []
        # time: n
        while i < len(intervals):
            if i + 1 < len(intervals) and cur[1] >= intervals[i+1][0]:
                cur = [min(cur[0], intervals[i+1][0]), max(cur[1], intervals[i+1][1])]
            else:
                res.append(cur)
                if i + 1 < len(intervals):
                    cur = intervals[i+1]

            i += 1
        
        return res
        