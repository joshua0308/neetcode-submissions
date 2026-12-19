class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        # arr where arr[i] is the most money you can steal up to that point
        # nums = [3,4,3]
        # arr  = [3,4,4]
        # arr[i] = either bring arr[i-1] over or arr[i-2] + nums[i]
        def dp(nums):
            numlen = len(nums)
            if numlen == 1:
                return nums[0]

            arr = [0] * numlen
            arr[0] = nums[0]
            arr[1] = max(nums[0], nums[1])

            for i in range(2, numlen):
                add_cur = arr[i-2] + nums[i]
                skip_cur = arr[i-1]
                arr[i] = max(add_cur, skip_cur)

            return arr[-1]

        # first and last house can never be together
        # have two runs:
        # - first house O and last house X -> nums[:-1]
        # - first house X and last house O -> nums[1:]
        return max(dp(nums[1:]), dp(nums[:-1]))

    def robDfsWithCache(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        # houses are in a circle
        # constraints:
        # # of houses? 1 - 100
        # money amount? negative? 0 - 100
        # [1, 2, 3]
        # can't rob 1,3 bc 1 and 3 are connected
        # if you start at first house, cannot rob last house
        # if you start at second house, you can rob last house
        # maybe we can use a flag?
        cache = {}
        # you have two decisions to make
        # nums[i] + money(i+2) or nums[i+1]
        def dfs(i, flag):
            if i >= len(nums):
                return 0
            if i == len(nums) - 1 and flag:
                return 0

            if (i, flag) in cache:
                return cache[(i, flag)]

            res1 = dfs(i+1, flag)
            res2 = dfs(i+2, flag)

            cache[(i+1), flag] = res1
            cache[(i+2), flag] = res2
            
            # either select next house
            # or select this house and the one after
            return max(res1, nums[i] + res2)

        # time: each recursive function leads to two more functions so it is 2^n
        # space: cache is n. recursive call stack is n.
        return max(dfs(0, True), dfs(1, False))

        