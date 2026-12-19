class Solution:
    def countBits(self, n: int) -> List[int]:
        # iterate over n
        # count 1 bit for each number
        # append to res list

        # time: constant
        # time complexity is actually log n bc we are keep dividing the number by half
        # n >> 1 is equivalent to n // 2
        def count_bit(num):
            count = 0
            while num:
                count += num % 2
                num = num // 2
            return count

        # time: n
        res = []
        for i in range(n+1):
            print(i)
            res.append(count_bit(i))

        return res