class Solution:
    def combinationSumBinary(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(i, arr, arr_sum):
            if arr_sum == target:
                res.append(arr.copy())
                return
            if arr_sum > target:
                return
            if i > len(nums)-1:
                return
            
            num = nums[i]
            arr.append(num)
            dfs(i,arr,arr_sum+num)
            arr.pop()
            dfs(i+1,arr,arr_sum)

        dfs(0, [], 0)

        return res


    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # nums = [2,5,6,9] 
        # target = 9
        # Output: [[2,2,5],[9]]
        res = []
        nums.sort()

        def dfs(arr, start, arr_sum):
            if arr_sum == target:
                res.append(arr.copy())
                return
            
            if arr_sum > target:
                return

            for i in range(start, len(nums)):
                nei = nums[i]
                if (arr_sum + nei) > target:
                    return
                arr.append(nei)
                dfs(arr, i, arr_sum + nei)
                arr.pop()

            
        dfs([], 0, 0)

        return res