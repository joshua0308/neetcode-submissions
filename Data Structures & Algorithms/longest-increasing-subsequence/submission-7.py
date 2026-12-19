class Solution:
    def lengthOfLISDp(self, nums: List[int]) -> int:
        # [1,2,4,3]
        # dp[i] = longest subseq starting from i
        # given
        # dp[len(nums)-1] = 1
        # relation
        # dp[i] = max(1, 1+dp[j] if num[j] > num[i]) where j > i

        dp = [1] * len(nums)
        for i in range(len(nums)-1, -1, -1):
            for j in range(i+1, len(nums)):
                if nums[j] > nums[i]:
                    dp[i] = max(dp[i], 1+dp[j])

        return max(dp)

    def lengthOfLIS(self, nums: List[int]) -> int:
        # [9,1,4,2,3,3,7]
        cache = {}
        def find_max(i):
            if i == 0:
                return 1
            if i in cache:
                return cache[i]
            
            res = 1
            # flag = False
            # time: n
            for j in range(0, i):
                if nums[j] < nums[i]:
                    res = max(res, 1+find_max(j))
                    # flag = True
            
            # ans = res + 1 if flag else 1
            cache[i] = res
            return res

        res = 1
        # time: n
        for i in range(len(nums)):
            res = max(res, find_max(i))
        
        return res

                
