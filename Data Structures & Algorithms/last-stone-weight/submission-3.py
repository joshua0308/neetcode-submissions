class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # iterate stones and multiply by -1
        # heapify stones
        # while stones length > 1
        # pop twice
        # if same, continue
        # else, subtract big - small, push it back to heap
        heap = [stone * -1 for stone in stones]
        heapq.heapify(heap) # linear

        while len(heap) > 1:
            s1 = heapq.heappop(heap) * -1
            s2 = heapq.heappop(heap) * -1
            # if s1 == s2:
            #     continue
            # s3 = s1 - s2 if s1 > s2 else s2 - s1
            # heapq.heappush(heap, -s3)
            if s1 > s2:
                heapq.heappush(heap, -(s1 - s2))
        
        return heap[0] * -1 if len(heap) > 0 else 0
        # time: n + n log n

        