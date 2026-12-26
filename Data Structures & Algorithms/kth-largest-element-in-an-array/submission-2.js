class Solution {
    /**
     * @param {number[]} nums
     * @param {number} k
     * @return {number}
     */
    findKthLargest(nums, k) {
        // console.log(MinPriorityQueue)
        // queue.size(), queue.pop(), queue.push(x), queue.front()
        // this would be hard without the min heap implementation
        // in min heap, push and pop are log n

        // min heap keeps the smallest at the top
        // if we keep the min heap at size k, we can get the smallest of that size which is the kth largest
        let queue = new MinPriorityQueue();
        for (let num of nums) {
            queue.push(num)
            if (queue.size() > k) {
                queue.pop()
            }
        }
        return queue.front()
        // time: n * log k for iterating over nums and pushing/popping for min heap of size k
        // space: n for min heap
    }

    findKthLargestSort(nums, k) {
        // sort the arr and return kth element
        nums.sort((a,b) => b-a)
        return nums[k-1]
        // time: n log n
        // space: 1
    }
}
