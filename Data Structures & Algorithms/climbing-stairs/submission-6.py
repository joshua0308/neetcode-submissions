class Solution:
    def __init__(self):
        self.cache = {}


    def climbStairs(self, n):
        cache = {}
        def dfs(i):
            if i in cache:
                return cache[i]
            if i == n:
                return 1
            
            if i > n:
                return 0
            
            res = dfs(i+1) + dfs(i+2)
            cache[i] = res
            return res

        # n = 2
        return dfs(0)


    def climbStairsDP(self, n: int) -> int:
        # dynamic programming way
        if n == 1:
            return 1
        if n == 2:
            return 2

        arr = [0] * (n+1)
        arr[0] = 0
        arr[1] = 1
        arr[2] = 2

        for i in range(3, n+1):
            # print('i', i)
            arr[i] = arr[i-1] + arr[i-2]

        return arr[n]

    def climbStairsRecursion(self, n: int) -> int:
        # n = 2
        # 1, 1
        # 2

        # n = 3
        # 1, 1, 1
        # 1, 2
        # 2, 1

        # n = 4
        #   3   2
        # 2  1  1  0

        # 1 2 3 4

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