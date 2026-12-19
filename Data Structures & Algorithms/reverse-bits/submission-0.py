class Solution:
    def reverseBits(self, n: int) -> int:
        # what is the position of bit i after reversing the bits?
        # position before = 0, position after = 31
        # pos = 32 - i - 1 = 31 - i

        # iterate over int
        res = 0
        i = 0
        while n:
            print('n', n)
            bit = n % 2
            print('bit', bit)
            res += 2 ** (31-i) * bit
            print('res', res)
            n = n >> 1
            i += 1
        
        return res


"""
2^0 * 0 or 1
2^1 * 0 or 1
2^2 * 0 or 1

2^(31-i) * (0 or 1)


"""