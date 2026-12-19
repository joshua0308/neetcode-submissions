class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        while n:
            # get remainder of 2
            # this gets the 1 at the rightmost
            res += n % 2
            # shift the bits to the right by one (you could also divide by 2. similar to how you can divide by 10)
            n = n >> 1
            # n = n // 2
        return res
