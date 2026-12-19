class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # max sequence is len(nums)
        # min sequence is 0
        # create a map of nums and initialize to none
        # for each num, look for num-1 or num+1
        # if it exists, add as value
        # iterate over map
        # follow each sequence and get the longest sequence
        numset = set(nums)
        longest = 0

        for num in nums:
            if (num-1) not in numset:
                count = 1
                while num+count in numset:
                    count += 1
                
                longest = max(longest, count)
        
        return longest
        # time: N - iterate once to create the set. iterate second time to find the sequence.
        # space: N - create the set.


    def longestConsecutiveSort(self, nums: List[int]) -> int:
        # sort
        # find the longest sequence
        # n log n
        nums.sort()
        if len(nums) == 0:
            return 0

        max = 1
        count = 1
        for i in range(1, len(nums)):
            if nums[i] == nums[i-1] + 1:
                count += 1
            elif nums[i] == nums[i-1]:
                count = count
            else:
                count = 1
            
            if count > max:
                max = count
            
        return max
