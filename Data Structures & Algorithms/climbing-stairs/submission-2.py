class Solution:
    def __init__(self):
        self.cache = {}

    def climbStairs(self, n: int) -> int:
        # n = 2
        # 1, 1
        # 2

        # n = 3
        # 1, 1, 1
        # 1, 2
        # 2, 1

        # n = 4
        # 1, 1, 1, 1
        # 1, 1, 2
        # 1, 2, 1
        # 2, 1, 1
        # 2, 2
        if n <= 0:
            return 0

        if n == 1:
            return 1
        
        if n == 2:
            return 2

        if n in self.cache:
            return self.cache[n]
        
        res = self.climbStairs(n-1) + self.climbStairs(n-2)
        self.cache[n] = res
        return res