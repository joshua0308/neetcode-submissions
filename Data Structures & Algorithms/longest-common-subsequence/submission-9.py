class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # c a t
        # c r a b t

        # dp[i][j] = lcs of t1 starting at i and t2 starting at j
        """
            c   a    t
        c            1
        r            1
        a       2    1
        b   1   1    1
        t   1   1    1  
        """
        # dp[i][j] = if t1[i] == t2[j] ? 1 : 0 + max(dp[i+1][j], dp[i][j+1])
        # make a grid of m * n
        # m = len(text1) + 1
        # n = len(text2) + 1
        # default to 0 for every cell
        grid = [[0 for _ in range(len(text2) + 1)] for _ in range(len(text1) + 1)]
        # print(grid)
        # text1="bsbininm"
        # text2="jmjkbkjkv"
        for i in range(len(text1)-1, -1, -1):
            for j in range(len(text2)-1,-1,-1):
                adder = 0
                if text1[i] == text2[j]:
                    # print('i,j', i, j)
                    # print('text1[i]', text1[i])
                    # print('text2[j]', text2[j])
                    adder = 1
                    grid[i][j] = 1 + grid[i+1][j+1]
                else:
                    grid[i][j] = max(grid[i+1][j], grid[i][j+1])
                # print('grid[i][j]', grid[i][j])
        
        # print(grid)
        """
        bsbininm

           j  m  j  k  b  k  j  k  v
        b [2, 2, 2, 2, 2, 0, 0, 0, 0, 0]
        s [1, 1, 1, 1, 1, 0, 0, 0, 0, 0]
        b [1, 1, 1, 1, 1, 0, 0, 0, 0, 0]
        i [1, 1, 0, 0, 0, 0, 0, 0, 0, 0]
        n [1, 1, 0, 0, 0, 0, 0, 0, 0, 0]
        i [1, 1, 0, 0, 0, 0, 0, 0, 0, 0]
        n [1, 1, 0, 0, 0, 0, 0, 0, 0, 0]
        m [1, 1, 0, 0, 0, 0, 0, 0, 0, 0]
          [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        """
        return grid[0][0]


        # return 1

    def longestCommonSubsequenceDfsCache(self, text1: str, text2: str) -> int:
        # validation
        # are inputs in alphabet? are they lowercase?
        # length of input strings? 1~100
        
        # given
        # max subsequence = min(text1, text2)
        # if text1 == text2, return length(text1)

        # plan
        # find the subsequence of shorter text and see if it exists in longer text
        # finding all subsequence of a given string n^2
        # checking if subsequence exists in a given string n
        # time: n1 * n2^2
        # c a t
        # 0 1 2
        # c r a b t
        # 0 1 2 3 4

        # a
        # a

        # a
        # b
        # divide into subproblems! this is hard..
        # if characters are equal at index, we increment one and recurse
        # 1 + dfs
        # but what do we do when characters are not equal at index?
        # we could either increment text1 or text2
        # so try both and take the greater one
        cache = {}

        def dfs(i,j):
            if i >= len(text1) or j >= len(text2):
                return 0

            if (i,j) in cache:
                return cache[(i,j)]

            if text1[i] == text2[j]:
                return 1 + dfs(i+1,j+1)
            
            cache[(i,j)] = max(dfs(i+1,j), dfs(i,j+1))
            return cache[(i,j)]

        return dfs(0,0)
