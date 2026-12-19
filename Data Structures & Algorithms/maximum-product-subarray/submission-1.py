class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # len of nums? 1 ~ 1000
        # range of num? -10 ~ 10
        # what if empty list? return 0
        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return nums[0]
        # -2 3 -5
        # brute force
        # compute every subarray
        res = nums[0]
        for i in range(len(nums)):
            sum = 1
            for j in range(i, len(nums)):
                sum *= nums[j]
                res = max(sum, res)
        
        return res
        