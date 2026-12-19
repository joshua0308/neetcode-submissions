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

        while left <= right:
            mid = (right + left) // 2
            print({"left": left, "mid":mid,"right":right})

            if target == nums[mid]:
                return mid
            elif target == nums[left]:
                return left
            elif target == nums[right]:
                return right

            if nums[left] < nums[mid] and target > nums[left] and target < nums[mid]:
                right = mid - 1
            elif nums[left] > nums[mid] and target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        
        return -1