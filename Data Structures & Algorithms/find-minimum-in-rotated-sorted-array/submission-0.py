class Solution:
    def findMin(self, nums: List[int]) -> int:
        # iterate over nums
        # if nums[i-1] > nums[i] return nums[i]
        # if exit loop, return nums[0]

        for i in range(1, len(nums)):
            if nums[i-1] > nums[i]:
                return nums[i]
        return nums[0]
