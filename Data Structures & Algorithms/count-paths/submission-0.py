class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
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

        