class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # longest possible substring = len(s)
        # shortest possible substring = 0
        # left and right pointers
        l = 0
        r = 0
        res = 0
        hash = set()

        while r < len(s):
            while s[r] in hash:
                hash.remove(s[l])
                l += 1
                # increment left pointer until no duplicates
            hash.add(s[r])
            res = max(res, r - l + 1)
            r += 1
        
        return res


        