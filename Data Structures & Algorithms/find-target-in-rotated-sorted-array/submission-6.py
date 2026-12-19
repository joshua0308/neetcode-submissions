class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # if it's sorted
        # binary search is the most efficient
        # 3, 4, 5, 6, 1, 2
        # left  3, 4, 5
        # right 6, 1, 2
        # if left < mid and target > left and target < mid:
        # go left
        # if left > mid and target < mid
        # go left
        # else
        # go right
        left = 0
        right = len(nums) - 1

        # [4,5,6,7,0,1,2]
        while left <= right:
            mid = (right + left) // 2
            print({"left": left, "mid":mid,"right":right})

            if target == nums[mid]:
                return mid

            # if left is sorted (nums[left] < nums[middle])
            # - if target is in left range
            # if left is unsorted
            # - if target is in right range

            # if right is sorted, check if target is in right range
            # if right is unsorted, check if target is in left range

            # if right is sorted (nums[middle] < nums[right])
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