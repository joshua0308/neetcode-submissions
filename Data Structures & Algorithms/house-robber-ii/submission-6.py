class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        # arr where arr[i] is the most money you can steal up to that point
        # nums = [3,4,3]
        # arr  = [3,4,4]
        # arr[i] = either bring arr[i-1] over or arr[i-2] + nums[i]
        # we need to know if arr[i] includes first house
        # need another data structure to keep the flags
        def dp(nums):
            numlen = len(nums)
            if numlen == 1:
                return nums[0]
            if numlen == 2:
                return max(nums[0], nums[1])
            

            arr = [0] * numlen
            arr[0] = nums[0]
            arr[1] = max(nums[0], nums[1])

            # flag = [False] * numlen
            # flag[0] = True

            # iterate from i=2
            for i in range(2, numlen):
                # num = 0 if i == numlen-1 and flag[i-2] == True else nums[i]

                add_cur = arr[i-2] + nums[i]
                skip_cur = arr[i-1]
                arr[i] = max(add_cur, skip_cur)

                # if add_cur > skip_cur:
                #     arr[i] = add_cur
                #     flag[i] = flag[i-2]
                # else:
                #     arr[i] = skip_cur
                #     flag[i] = flag[i-1]
            
            # print(arr)
            # print(flag)
            return arr[-1]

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
        def money(i, has_first):
            if i >= len(nums):
                return 0
            if i == len(nums) - 1 and has_first:
                return 0

            if (i, has_first) in cache:
                return cache[(i, has_first)]

            res1 = money(i+1, has_first)
            res2 = money(i+2, has_first)

            cache[(i+1), has_first] = res1
            cache[(i+2), has_first] = res2
            
            # either select next house
            # or select this house and the one after
            return max(res1, nums[i] + res2)

        # time: each recursive function leads to two more functions so it is 2^n
        # space: cache is n. recursive call stack is n.
        return max(money(0, True), money(1, False))

        