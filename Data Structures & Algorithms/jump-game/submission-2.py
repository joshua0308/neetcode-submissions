class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # nums = [1,2,0,1,0]
        # True
        if len(nums) == 1:
            return True
        
        goal = len(nums) - 1
        for i in range(len(nums)-2, -1, -1):
            if (i + nums[i]) >= goal:
                goal = i

        return goal == 0

    def canJumpDfsCache(self, nums: List[int]) -> bool:
        # if nums[i] is 0, then it is a dead end unless it's the last num
        # dfs(i) -> bool
        # dfs(i) = can reach end starting from position i?
        # try all jumps till max jump length
        # if i = len(nums)-1, return true
        # if any returns true, return true
        # else, return false
        
        # edge case
        # if nums length = 1, return true
        if len(nums) == 1:
            return True
        
        cache = {}

        def dfs(i):
            if i == len(nums) - 1:
                return True
            
            if nums[i] == 0:
                return False

            if i in cache:
                return cache[i]
            
            for j in range(1, nums[i]+1):
                if dfs(i+j):
                    cache[i+j] = True
                    return True
            
            cache[i] = False
            return False

        return dfs(0)
