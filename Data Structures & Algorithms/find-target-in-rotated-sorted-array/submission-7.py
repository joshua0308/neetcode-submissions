class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (right + left) // 2

            if target == nums[mid]:
                return mid

            # if left is sorted
            #   if target is in left range, move left
            #   else (if target is not in left range), move right
            # else (if right is sorted)
            #   if target is in right range, move right
            #   else (if target is not in right range), move left
            if nums[left] <= nums[mid]:
                if target >= nums[left] and target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if target <= nums[right] and target > nums[mid]:
                    left = mid + 1
                else:
                    right = mid - 1
        
        return -1