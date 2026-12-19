class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = defaultdict(int)
        # when is window valid
        # length - max freq <= k
        # length = r - l + 1

        l = 0
        r = 0
        maxlen = 0
        maxf = 0

        def getmaxf():
            res = 0
            for v in count.values():
                res = max(res, v)
            return res

        while r < len(s):
            # when is it not valid?
            # if (len - maxf) > k
            # len = r - l + 1
            count[s[r]] += 1
            maxf = getmaxf()
            # length = r - l + 1

            while (r - l + 1 - maxf) > k:
                count[s[l]] -= 1
                l += 1

            maxlen = max(maxlen, r - l + 1)
            r += 1
            # logic for sliding
            # while len - maxf > k
            # increment left

            # when is it valid?
            # if (len - maxf) <= k
            # maxf = getmaxf()


            
        return maxlen
