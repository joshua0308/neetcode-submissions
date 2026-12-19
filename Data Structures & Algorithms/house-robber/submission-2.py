class Solution:
    def rob(self, nums: List[int]) -> int:
        # if len = 1, return nums[0]
        # if len = 2, return max(nums[0], nums[1])
        if len(nums) == 1:
            return nums[0]
        
        if len(nums) == 2:
            return max(nums[0], nums[1])

        arr = [0] * len(nums)
        arr[0], arr[1] = nums[0], max(nums[0], nums[1])

        # arr[i] = max money you can steal at i
        # time: linear
        # space: linear
        for i in range(2, len(nums)):
            # decision: steal or not steal
            # steal: add current money arr[i-2] + nums[i]
            # not steal: copy over arr[i-1]
            arr[i] = max(arr[i-1], arr[i-2] + nums[i])
        
        return arr[len(nums)-1]