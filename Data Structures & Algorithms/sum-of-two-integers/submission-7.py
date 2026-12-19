class Solution:
    def getSumNeetcode(self, a: int, b: int) -> int:
        MASK = 0xFFFFFFFF        # 32 bits all 1s
        MAX_INT = 0x7FFFFFFF     #  0111...1 (31 bits)

        # while there is carry
        while b != 0:
            atmp = a
            btmp = b

            # a is the partial sum
            a = (atmp ^ btmp) & MASK
            # b is the carry
            b = ((atmp & btmp) << 1) & MASK
        
        res = (a | b) & MASK

        if res <= MAX_INT:
            return res

        return ~(res ^ MASK)



    def getSum(self, a: int, b: int) -> int:
        MASK = 0xFFFFFFFF        # 32 bits all 1s
        MAX_INT = 0x7FFFFFFF     #  0111...1 (31 bits)
        carry = 0
        # i = 0
        res = 0
        print(bin(a), bin(b))

        for i in range(32):
            bit = (a & 1) ^ (b & 1) ^ carry
            if (a & 1 == 1 and b & 1 == 1) or (a & 1 == 1 and carry == 1) or (b & 1 == 1 and carry == 1):
                carry = 1
            else:
                carry = 0
            
            res += bit << i
            
            # i += 1
            a = a >> 1
            b = b >> 1
        
        # if carry == 1:
        #     res += 1 << 31

        if res > MAX_INT:
            return ~(res ^ MASK)

        
        return res