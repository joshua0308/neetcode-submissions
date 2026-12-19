class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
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
