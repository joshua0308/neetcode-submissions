class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        # houses are in a circle
        # constraints:
        # # of houses?
        # money amount? negative?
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
            if i > len(nums) - 1:
                return 0
            if i == len(nums) - 1 and has_first:
                return 0
            if i == len(nums) - 1:
                return nums[-1]
            if (i, has_first) in cache:
                return cache[(i, has_first)]

            res1 = money(i+2, has_first)
            res2 = money(i+1, has_first)

            cache[(i+2), has_first] = res1
            cache[(i+1), has_first] = res2

            return max(nums[i] + res1, res2)

        return max(money(0, True), money(1, False))

        