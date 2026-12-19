class Solution:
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
        if n == 1:
            return 1
        
        if n == 2:
            return 2
        
        return self.climbStairs(n-1) + self.climbStairs(n-2)