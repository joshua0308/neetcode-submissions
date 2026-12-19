class Solution:
    def countBits(self, n: int) -> List[int]:
        # iterate over n
        # count 1 bit for each number
        # append to res list

        def count_bit(num):
            count = 0
            while num:
                count += num % 2
                num = num >> 1
            return count

        res = []
        for i in range(n+1):
            print(i)
            res.append(count_bit(i))

        return res