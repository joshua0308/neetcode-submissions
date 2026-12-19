class Solution:
    def canJump(self, nums: List[int]) -> bool:
        max_jump = 0

        for i in range(len(nums)):
            # if we can't get to i, return false
            if i > max_jump:
                return False
            
            max_jump = max(max_jump, i+nums[i])
        
        return max_jump >= len(nums) - 1
            


    def canJumpBack(self, nums: List[int]) -> bool:
        if len(nums) == 1:
            return True
        
        goal = len(nums) - 1
        for i in range(len(nums)-2, -1, -1):
            if (i + nums[i]) >= goal:
                goal = i

        return goal == 0
        """
        The greedy approach is the most efficient way to solve Jump Game.
        The key insight is that we don't need to explore all jump options at each step.
        We only need to keep track of the furthest position we can reach as we scan through the array.
        """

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

        # 
        """
why is this n squared? i don't understand.
don't we compute dfs(i) only once?

so even if dfs(i) is cached,
in dfs(i), we need to check all the steps it can jump to. that will be a loop of its own and will add up to n.
so the total time complexity is n^2
1 loop for dfs(i)
1 loop for getting jumps in each dfs call

chatgpt
I see where the confusion is coming from 👍 — let's separate two different costs:

1. Cost of recursively expanding dfs(i)
Thanks to caching, dfs(i) is indeed expanded only once.
That means the recursive part (exploring subcalls) doesn't explode exponentially — you never recompute the same subtree.

2. Cost of the for loop inside each dfs(i)
Even if the recursive results are cached, the loop still runs its iterations the first time dfs(i) is computed.
For example, if nums[i] = 1000, then the first (and only) time you compute dfs(i), you'll still do up to 1000 iterations of the loop:
        """
