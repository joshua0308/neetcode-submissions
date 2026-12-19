class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # When two identical numbers are XORed, the result is 0.
        # XOR is “exclusive or” – it means one or the other, but not both.
        # c = a ^ b
        # can we xor the sum? no
        # we need to xor one by one
        res = 0
        for num in nums:
            res = res ^ num
        
        for num in range(len(nums)+1):
            res = res ^ num

        return res
        

    def missingNumberLinear(self, nums: List[int]) -> int:
        sum = 0
        # time: n
        for i in range(len(nums)+1):
            sum += i
        
        # time: n
        for num in nums:
            sum -= num
        
        return sum
        