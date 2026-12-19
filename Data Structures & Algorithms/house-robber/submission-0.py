class Solution:
    def rob(self, nums: List[int]) -> int:
        # if len = 1, return nums[0]
        # if len = 2, return max(nums[0], nums[1])
        if len(nums) == 1:
            return nums[0]
        
        if len(nums) == 2:
            return max(nums[0], nums[1])

        arr = [0] * len(nums)
        arr[0], arr[1], arr[2] = nums[0], nums[1], nums[0] + nums[2]

        # iterate over nums and update arr
        # arr[i] = max(arr[i-2], arr[i-3]) + nums[i]
        for i in range(3, len(nums)):
            arr[i] = max(arr[i-2], arr[i-3]) + nums[i]
        
        return max(arr[len(nums)-1], arr[len(nums)-2])