class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # sort intervals by start
        intervals.sort(key=lambda x: x[0])
        # print(intervals)
        i = 0
        cur = intervals[0]
        res = []
        while i < len(intervals):
            if i + 1 < len(intervals) and cur[1] >= intervals[i+1][0]:
                cur = [min(cur[0], intervals[i+1][0]), max(cur[1], intervals[i+1][1])]
                # i += 1
            else:
                res.append(cur)
                if i + 1 < len(intervals):
                    cur = intervals[i+1]

            i += 1
        
        # res.append(cur)
        

        return res
        