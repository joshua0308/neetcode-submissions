class Solution:
    def lengthOfLISDp(self, nums: List[int]) -> int:
        # [1,2,4,3]
        # dp[i] = longest subseq starting from i
        # given
        # dp[len(nums)-1] = 1
        # relation
        # dp[i] = max(1, 1+dp[j] if num[j] > num[i]) where j > i

        # top down
        # dp[i] = max lis starting from i
        dp = [1] * len(nums)
        for i in range(len(nums)-1, -1, -1):
            for j in range(i+1, len(nums)):
                if nums[j] > nums[i]:
                    dp[i] = max(dp[i], 1+dp[j])

        return max(dp)


    def lengthOfLIS(self, nums: List[int]) -> int:
        # bottom up
        # dp[i] = max lis ending in i
        # cache = { i: 1 for i in range(len(nums))}
        # print(cache)
        cache = {}
        # max lis ending in i
        def find_max(i):
            if i == 0:
                return 1
            if i in cache:
                return cache[i]
            
            # res = 1
            # time: n
            cache[i] = 1
            for j in range(0, i):
                if nums[j] < nums[i]:
                    cache[i] = max(cache[i], 1+find_max(j))
            
            # cache[i] = res
            return cache[i]

        res = 1
        # time: n
        for i in range(len(nums)):
            res = max(res, find_max(i))
        
        return res

                
