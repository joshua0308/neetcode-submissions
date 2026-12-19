class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # sort
        # find the longest sequence
        nums.sort()
        print(nums)
        if len(nums) == 0:
            return 0
            
        max = 1
        res = 1
        for i in range(1, len(nums)):
            if nums[i] == nums[i-1] + 1:
                res += 1
            elif nums[i] == nums[i-1]:
                res = res
            else:
                res = 1
            
            if res > max:
                max = res
            
        return max
