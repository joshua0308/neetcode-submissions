class MedianFinder:

    def __init__(self):
        # [lower..., upper...]
        # lower should be max heap
        # upper should be min heap
        self.lower = [] # max heap
        self.upper = [] # min heap
        

    def addNum(self, num: int) -> None:
        # if num is greater than lower, add to upper
        # else add to lower
        if len(self.upper) and num < self.upper[0]:
            heapq.heappush(self.lower, -num)
        else:
            heapq.heappush(self.upper, num)
        # heapq.heappush(self.lower)

        while len(self.lower) > len(self.upper):
            n = heapq.heappop(self.lower)
            heapq.heappush(self.upper, -n)

        while len(self.upper) > len(self.lower) + 1:
            n = heapq.heappop(self.upper)
            heapq.heappush(self.lower, -n)

        # if lower len and upper len differ by more than one
        # rebalance

    def findMedian(self) -> float:
        l = self.lower[0] * -1 if len(self.lower) > 0 else 0
        u = self.upper[0] if len(self.upper) > 0 else 0

        if len(self.lower) == len(self.upper):
            return (l+u) / 2
        elif len(self.lower) > len(self.upper):
            return l
        else:
            return u
        
        