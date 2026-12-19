class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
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
        # if characters are equal at index, we increment one and recurse
        # 1 + dfs
        # but what do we do when characters are not equal at index?
        # we could either increment text1 or text2
        cache = {}

        def dfs(i,j):
            if i >= len(text1) or j >= len(text2):
                return 0

            if (i,j) in cache:
                return cache[(i,j)]

            if text1[i] == text2[j]:
                return 1 + dfs(i+1,j+1)
            
            inc1 = dfs(i+1,j)
            inc2 = dfs(i,j+1)
            cache[(i,j)] = max(inc1, inc2)
            return cache[(i,j)]

        return dfs(0,0)
        # res = 0
        # for i in range(len(text1)):
        #     res = max(dfs(i,0),res)
        # return res
