class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        i = 0
        res = []

        # insert while interval end is less than new interval start
        while i < len(intervals) and intervals[i][1] < newInterval[0]:
            res.append(intervals[i])
            i += 1

        # while overlapping, merge
        # while i < len(intervals) and (newInterval[0] >= intervals[i][0] or (newInterval[1] >= intervals[i][0] and newInterval[1] <= intervals[i][1])):
        #     newInterval = [min(newInterval[0], intervals[i][0]), max(newInterval[1], intervals[i][1])]
        while i < len(intervals) and newInterval[1] >= intervals[i][0]:
            newInterval = [min(newInterval[0], intervals[i][0]), max(newInterval[1], intervals[i][1])]
            i += 1
        
        res.append(newInterval)


        # after merge, insert the rest
        while i < len(intervals):
            res.append(intervals[i])
            i += 1
        
        return res



    def insertGreedy(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        for i in range(len(intervals)):
            interval = intervals[i]

            if newInterval[1] < interval[0]:
                res.append(newInterval)
                return res + intervals[i:]
            elif newInterval[0] > interval[1]:
                res.append(interval)
            else:
                newInterval = [min(newInterval[0], interval[0]), max(newInterval[1], interval[1])]
        
        res.append(newInterval)
        return res

    def insertNaive(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # what is tricky?
        # merging intervals in the original list after inserting newInterval
        # when is an interval overlapping?
        # given i1 and i2
        # if i2 start OR end is in between i1
        # when should we insert newInterval?
        # insert at i, if i2 start is greater than i1-1 end AND i2 end is less than i1 start
        # edge case at i=0 bc there is no i-1
        # we also need to compare i with i+1 to see if it can be merged before pushing to new arr

        # iterate over intervals
        # if newInterval overlaps, merge with interval
        if len(intervals) == 0:
            return [newInterval]

        def is_overlap(i1, i2):
            print(i1, i2)
            if i1[0] >= i2[0] and i1[0] <= i2[1] or i1[1] >= i2[0] and i1[1] <= i2[1]:
                return True
            
            if i2[0] >= i1[0] and i2[0] <= i1[1] or i2[1] >= i1[0] and i2[1] <= i1[1]:
                return True

            return False

        res = []
        skip = set()
        for i in range(len(intervals)):
            # print('i', i)
            if i in skip:
                continue
            # insert case
            if i == 0 and newInterval[1] < intervals[0][0]:
                res.append(newInterval)
                res.append(intervals[0])
                continue
            
            if newInterval[0] > intervals[i-1][1] and newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                res.append(intervals[i])
                continue
            
            if i == len(intervals)-1 and newInterval[0] > intervals[i][1]:
                res.append(intervals[i])
                res.append(newInterval)
                continue
            
            # merge case
            # if i2 start is in between i1
            if is_overlap(newInterval, intervals[i]):
                merged = [min(newInterval[0], intervals[i][0]), max(newInterval[1], intervals[i][1])]
                print(merged)
                while i+1 < len(intervals) and is_overlap(merged, intervals[i+1]):
                    # print('merge', merged,intervals[i+1],is_overlap(merged, intervals[i+1]))
                    skip.add(i+1)
                    merged = [min(merged[0], intervals[i+1][0]), max(merged[1], intervals[i+1][1])]
                    i += 1
                res.append(merged)
                continue
                # i += 1
            
            res.append(intervals[i])
        
        return res
            
