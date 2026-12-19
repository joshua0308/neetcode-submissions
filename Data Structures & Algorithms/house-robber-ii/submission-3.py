class Solution:
    def rob(self, nums: List[int]) -> int:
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
            # if i > len(nums) - 1, return 0
            # if i == len(nums) - 1 and has_first, return 0
            # if i == len(nums) -1, return nums[-1]
            if i >= len(nums):
                return 0
            if i == len(nums) - 1 and has_first:
                return 0

            # if i == len(nums) - 1:
            #     return nums[-1]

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

        