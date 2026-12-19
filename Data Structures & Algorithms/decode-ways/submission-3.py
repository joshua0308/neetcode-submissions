class Solution:
    def numDecodings(self, s: str) -> int:
        # edge cases?
        # only digit? yes
        # s length? 1-100
        # if start with 0? invalid. return 0
        # A -> 1
        # Z -> 26
        """
        123
              start
            1       12
         2   23    3

        at each index, we have two choices:
        1. use the next digit
        2. use the next two digits

        total possibility = count from using next digit + count from using next two digits
        
        base case?
        when is it not a valid path?
        when number is not between 1-26
        in that case, there is no valid answer, so we do not count

        when is it a valid path?
        when number is valid and we are at the end of the string
        """
        cache = {}
        def dfs(idx, two_digit):
            if (idx, two_digit) in cache:
                return cache[(idx, two_digit)]

            if int(s[idx]) == 0:
                return 0

            if idx + (1 if two_digit else 0) >= len(s):
                return 0
            
            if two_digit:
                if idx + 1 > len(s) - 1:
                    return 0
                

                num = int(f'{s[idx]}{s[idx+1]}')
                if num < 1 or num > 26:
                    return 0
                
                if idx + 1 == len(s) - 1:
                    return 1
            else:
                if idx > len(s) - 1:
                    return 0
                num = int(s[idx])
                if num < 1 or num > 26:
                    return 0
                
                if idx == len(s) - 1:
                    return 1
            
            inc = 2 if two_digit else 1
            one = dfs(idx + inc, False)
            two = dfs(idx + inc, True)

            cache[(idx+inc, False)] = one
            cache[(idx+inc, True)] = two

            return one + two

        # 2261
        #      start
        #    2        22
        #  2   26    6   61
        #6  61  1   1
        one = dfs(0, False)
        two = dfs(0, True)

        return one + two

        