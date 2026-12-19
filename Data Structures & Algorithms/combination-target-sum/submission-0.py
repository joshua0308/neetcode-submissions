class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # nums = [2,5,6,9] 
        # target = 9
        # Output: [[2,2,5],[9]]

        res = []
        def dfs(arr, start):
            add = sum(arr)
            # print('arr', arr)
            # print('add', add)
            if add == target:
                print('add == target', arr)
                res.append(arr.copy())
                return
            
            if add > target:
                # print('add > target', arr)
                return

            for i in range(start, len(nums)):
                nei = nums[i]
                arr.append(nei)
                dfs(arr, i)
                arr.pop()

            
        dfs([], 0)

        return res