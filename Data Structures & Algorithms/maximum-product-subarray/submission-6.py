class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # edge case
        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return nums[0]

        cur_max = nums[0]
        cur_min = nums[0]
        res = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]
            max_tmp = max(cur_max * num, cur_min * num, num)
            cur_min = min(cur_max * num, cur_min * num, num)
            cur_max = max_tmp
            res = max(res, cur_max)

        return res



    def maxProductDPLinearMemory(self, nums: List[int]) -> int:
        # dp
        """
        [-2 1]
        when adding another element
        there are 3 choices
        - starting new subarray
        - multiplying with prev max
        - multiplying with prev min

        
            [-2 1 -1]
        max [-2 1  6]
        how to determine max
        max(num * max[i-1], num * min[i-1], num)

        min [-2 -2 -3]
        min(num * max[i-1], num * min[i-1], num)
        """
        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return nums[0]

        max_nums = [nums[0]]
        min_nums = [nums[0]]

        res = nums[0]

        for i in range(1, len(nums)):
            # print(i, max_nums, min_nums)
            num = nums[i]
            max_nums.append(max(num * max_nums[i-1], num * min_nums[i-1], num))
            min_nums.append(min(num * max_nums[i-1], num * min_nums[i-1], num))
            res = max(res, max_nums[-1])

        return res


    def maxProductBruteForce(self, nums: List[int]) -> int:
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
        # time: n^2
        