class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # what we know
        # bottom row is always one
        # right col is always one
        # we can start from m-2, n-2
        # what if m,n<2
        # then return 1
        # dp[m][n] = dp[m+1][n] + dp[m][n+1]
        dp = [[0 for _ in range(n)] for _ in range(m)]
        for i in range(n):
            dp[m-1][i] = 1
        for i in range(m):
            dp[i][n-1] = 1

        for i in range(m-2, -1, -1):
            for j in range(n-2, -1, -1):
                dp[i][j] = dp[i+1][j] + dp[i][j+1]
        print(dp)
        return dp[0][0]

    def uniquePathsDfsWithCache(self, m: int, n: int) -> int:
        # given
        # can only move down or right (2 choices)
        # m rows
        # n cols
        # start grid[0][0]
        # end   grid[m - 1][n - 1]

        # arr[m][n] = # of unique paths starting from m,n
        # arr[m][n] = arr[m+1][n] + arr[m][n+1]

        # base case:
        # if i,j == m,n, return 1
        # if out of bounds, return 0
        dp = {}
        def dfs(i,j):
            if i >= m or j >= n:
                return 0
            if i == m-1 and j == n-1:
                return 1
            if (i,j) in dp:
                return dp[(i,j)]
            
            res = dfs(i+1,j) + dfs(i,j+1)
            dp[(i,j)] = res
            return res
        
        return dfs(0,0)
        # time: brute force: 2^(m*n). for every cell, there are two choices.
        # time: cache: m*n. visit each cell only once.
        # space: m*n

        