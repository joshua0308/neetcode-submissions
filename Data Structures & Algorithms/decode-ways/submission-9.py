class Solution:
    def numDecodings(self, s: str) -> int:
        cache = {}

        def dfs(i):
            # what is the base case?
            # valid number: 1~26
            # if start with 0, then return 0
            # if i >= len(s), return 1
            if i >= len(s):
                return 1
            if s[i] == '0':
                return 0
            if i in cache:
                return cache[i]

            # count the ways when you include one digit
            cache[i+1] = dfs(i+1)
            count = cache[i+1]
            # count the ways when you include two digits
            # count only if the next two digits are valid (1~26)
            # recurse only after validating that we should enter
            if i+1 < len(s) and ((s[i] == '1') or (s[i] == '2' and int(s[i+1]) < 7)):
                cache[i+2] = dfs(i+2)
                count += cache[i+2]
            # return the sum
            return count

        return dfs(0)
