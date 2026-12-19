class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # at each step, decide whether to start over or not
        # initialize sum to first element
        # if nums has only one element, return that element
        # iterate starting at idx 1
        # add sum to nums[i], if sum is greater than nums[i], keep it. else, replace.
        
        sum = nums[0]
        res = sum
        for i in range(1, len(nums)):
            sum = max(sum + nums[i], nums[i])
            res = max(res, sum)

        return res
