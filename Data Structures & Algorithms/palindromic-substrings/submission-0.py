class Solution:
    def countSubstrings(self, s: str) -> int:
        # length of s? 1-1000
        # what if empty string? return 0
        # does it only contain alphabet? lowercase/uppercase? only lowercase
        # find palindrome? time: n
        # iterate over s? time: n
        count = 0
        for i in range(len(s)):
            # find odd palindrome
            l = i
            r = i
            while l >=0 and r < len(s) and s[l] == s[r]:
                # decrement l
                # increment r
                # increment count
                l -= 1
                r += 1
                count += 1

            # find even palindrome
            l = i
            r = i+1
            while l >=0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
                count += 1
        
        return count
        