class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # for each num, multiple all the other numbers
        output = []
        for i in range(len(nums)):
            ans = 1
            for j in range(len(nums)):
                if j == i:
                    continue
                ans *= nums[j]
            output.append(ans)
        return output
        