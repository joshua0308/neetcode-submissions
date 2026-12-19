class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # [9,1,4,2,3,3,7]

        def find_max(i):
            if i == 0:
                return 1
            
            res = 1
            flag = False
            for j in range(0, i):
                if nums[j] < nums[i]:
                    res = max(res, find_max(j))
                    flag = True
            
            return res + 1 if flag else 1

        res = 1
        for i in range(len(nums)):
            res = max(res, find_max(i))
        
        return res

                
