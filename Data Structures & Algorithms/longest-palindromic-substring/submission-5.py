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
        def get_palindrome(l, r):
            if r >= len(s) or l < 0 or s[l] != s[r]:
                return l, r

            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1

            # return s[l+1:r]
            return l+1, r

        def get_palindrome_odd(i):
            l = i
            r = i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1

            # return s[l+1:r]
            return l+1, r

        def get_palindrome_even(i):
            # abbc
            l = i
            r = i+1
            # l=0, r=1
            # l=1, r=2
            # l=0, r=3
            if r == len(s) or s[l] != s[r]:
                return l, r

            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1

            return l+1, r
            # return s[l+1:r]

        res = (0, 1)
        # time: n
        for i in range(len(s)):
            # time: 2n
            odd_l, odd_r = get_palindrome(i, i)
            even_l, even_r = get_palindrome(i, i+1)
            # odd_l, odd_r = get_palindrome_odd(i)
            # even_l, even_r = get_palindrome_even(i)
            print('i', i)
            print('odd', odd_l, odd_r)
            print('even', even_l, even_r)
            # print('odd', odd)
            # print('even', even)
            max_l, max_r = res
            if (odd_r - odd_l) > (max_r - max_l):
                res = (odd_l, odd_r)
            if (even_r - even_l) > (max_r - max_l):
                res = (even_l, even_r)

        l, r = res
        print('res', res)
        return s[l:r]




        