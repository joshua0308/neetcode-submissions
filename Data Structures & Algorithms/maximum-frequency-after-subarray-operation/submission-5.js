class Solution {
    /**
     * @param {number[]} nums
     * @param {number} k
     * @return {number}
     */
    maxFrequency(nums, k) {
        // for each num in nums
        // find max count in every subarray
        let countK = 0;
        for (const num of nums) {
            if (num===k) {
                countK++;
            }
        }
        let res = countK;

        for (let n=1;n<=50;n++) {
            if (n===k) continue;
            for (let i=0; i<nums.length; i++) {
                let subCount = 0;
                let subCountK = countK;
                for (let j=i; j<nums.length; j++) {
                    if (nums[j]===n) {
                        subCount++;
                    } else if (nums[j]===k) {
                        subCountK--;
                    }
                    res = Math.max(res, subCount+subCountK)
                }
            }
        }
        return res;
    }
}
