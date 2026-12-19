class Solution:
    def longestPalindrome(self, s: str) -> str:
        # constraints
        # length of s? 1~1000. if len == 1, return s
        # what if there are multiple answers? return any

        # how to verify palindrome?
        # bab
        # two pointers left and right and compare the characters as you increment/decrement
        # ababd
        # for each left character, decrement right until you find the same character
        # check if palindrome and save if longer than max palindrome

        # n^3 = n for iterating left, n for iterating right for every left, n for checking palindrome
        """
        for l in range(len(s)):
            for r in range(len(s), -1, -1) backwords:
                if s[l] == s[r]:
                    is_palindrome(l, r)
        """

        """
        or you could go the other way
        start from center and count outwards
        n^2 = n for iterating s and n for checking palindrome
        """

        def get_palindrome_odd(i):
            l = i
            r = i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1

            return s[l+1:r]

        def get_palindrome_even(i):
            # abbc
            l = i
            r = i+1
            # l=0, r=1
            # l=1, r=2
            # l=0, r=3
            if r == len(s):
                return s[l]
            if s[l] != s[r]:
                return s[l]

            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1

            return s[l+1:r]

        res = s[0]
        # time: n
        for i in range(len(s)):
            # time: 2n
            odd = get_palindrome_odd(i)
            even = get_palindrome_even(i)
            print('i', i)
            print('odd', odd)
            print('even', even)
            if len(odd) > len(res):
                res = odd
            if len(even) > len(res):
                res = even

        return res




        