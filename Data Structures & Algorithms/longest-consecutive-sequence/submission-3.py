class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # max sequence is len(nums)
        # min sequence is 0
        # create a map of nums and initialize to none
        # for each num, look for num-1 or num+1
        # if it exists, add as value
        # iterate over map
        # follow each sequence and get the longest sequence
        map = defaultdict(None)
        for num in nums:
            map[num] = None

        for num in nums:
            if num-1 in map:
                map[num-1] = num
            
            if num+1 in map:
                map[num] = num+1
        
        print(map)
        max = 0
        for key in map:
            count = 1
            cur = key

            if not cur-1 in map:
                while map[cur] in map:
                    count += 1
                    cur = map[cur]
                
                if count > max:
                    max = count
        
        return max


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
