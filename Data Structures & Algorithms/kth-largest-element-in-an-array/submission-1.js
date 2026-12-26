class Solution {
    /**
     * @param {number[]} nums
     * @param {number} k
     * @return {number}
     */
    findKthLargest(nums, k) {
        // sort the arr and return kth element
        nums.sort((a,b) => b-a)
        // console.log({nums})
        return nums[k-1]
    }
}
