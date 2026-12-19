class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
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
                # res.append(newInterval)
        # does the new interval go before current interval?
        # does the new interval go after current interval?
        # if neither, they must be overlapping

        # we append all intervals to the output list that have an end value smaller than the start value of the new interval.
        # Then, we encounter one of three cases:
        # 1. we have appended all intervals
        # 2. we reach an interval whose start value is greater than the new interval’s end
        # 3. we find an overlapping interval

        # i think the key here is to update the newInterval
        # update the new interval if its end value is greater than or equal to the current interval's start value
        # in this case, new interval's end value becomes the current interval's end value
        # res = []
        # for i in range(len(intervals)):
        #     interval = intervals[i]

        #     if interval[1] < newInterval[0]:
        #         res.append(interval)
        #     elif interval[0] > newInterval[1] and (i == 0 or intervals[i-1][1] < newInterval[0]):
        #         print('here')
        #         res.append(newInterval)
        #         res.append(interval)
        #     else:
        #         newInterval = [min(newInterval[0], interval[0]), max(newInterval[1], interval[1])]
        #     # else:
        #     #     res.append(interval)
        
        # # how do you know when to push newInterval?
        # # after iteration ends, if newInterval start is greater than res[-1] end, append
        # if len(res) == 0:
        #     res.append(newInterval)
        # elif res[-1][1] < newInterval[0]:
        #     res.append(newInterval)
        # # if len(res) < len(intervals):
        # #     res.append(newInterval)
        
        # return res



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
            
