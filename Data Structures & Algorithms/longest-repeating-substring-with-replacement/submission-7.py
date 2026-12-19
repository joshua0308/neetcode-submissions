class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        time: string length
        space: unique # of characters in string
        """
        # max length will only be replaced when there is a new substring with higher most frequent character
        left = 0
        right = 0
        count = defaultdict(int)
        max_char = 0
        res = 0

        for right in range(len(s)):
            count[s[right]] += 1
            max_char = max(max_char, count[s[right]])

            # increment left when substring is invalid
            while (right - left + 1 - max_char) > k:
                count[s[left]] -= 1
                left += 1

            # calculate substring length and update res
            res = max(res, right - left + 1)

        return res

    def characterReplacementMtimesN(self, s: str, k: int) -> int:
        """
        time: length of string * # of unique characters in string
        space: # of unique characters in string
        """
        count = defaultdict(int)
        l = 0
        r = 0
        maxlen = 0

        for r in range(len(s)):
            count[s[r]] += 1
            # when is it not valid?
            # if (len - maxf) > k
            # len = r - l + 1

            # logic for sliding
            # while len - maxf > k
            # increment left
            while (r - l + 1 - max(count.values())) > k:
                count[s[l]] -= 1
                l += 1

            maxlen = max(maxlen, r - l + 1)
            
        return maxlen
