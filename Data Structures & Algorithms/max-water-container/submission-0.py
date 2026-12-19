class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        area = height * width
        height = min(left, right)
        width = right - left

        [1,7,2,5,4,7,3,6]

        1. brute force
        find every left right combination and get the area
        2. two pointer
        start from both end
        move the shorter side
        """

        l = 0
        r = len(heights) - 1
        area = 0

        while l < r:
            area = max(area, (r-l) * min(heights[l], heights[r]))
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        return area