class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # [1, 2, 4, 6]
        # [1, 1, 2, 8]
        output = [1] * len(nums)
        for i in range(len(nums)-1):
            output[i+1] = nums[i]*output[i]
        print(output)

        car = nums[-1]
        print(car)
        for i in range(len(nums)-2, -1, -1):
            output[i] = output[i] * car
            car = car * nums[i]
        return output

            


    def productExceptSelfMultiplePass(self, nums: List[int]) -> List[int]:
        # left and right arr
        # i: [1,2,4,6]
        # l: [1,2,8,48]
        # r: [48,48,24,6]
        # o[i] = l[i-1] * r[i+1]
        # if out of range, fallback to 1
        left = []
        right = []

        for i in range(len(nums)):
            if i == 0:
                left.append(nums[i])
            else:
                left.append(left[i-1]*nums[i])
        
        nums_reversed = nums.reverse()

        for i in range(len(nums)):
            if i == 0:
                right.append(nums[i])
            else:
                right.append(nums[i]*right[i-1])
        
        right.reverse()
        print(left, right)
        output = []
        for i in range(len(left)):
            if i == 0:
                output.append(right[i+1])
            elif i == len(left) - 1:
                output.append(left[i-1])
            else:
                print(i, left[i-1], right[i+1])
                output.append(left[i-1] * right[i+1])
        
        return output



    def productExceptSelfBruteForce(self, nums: List[int]) -> List[int]:
        # for each num, multiple all the other numbers
        output = []

        for i in range(len(nums)):
            ans = 1
            for j in range(len(nums)):
                if j == i:
                    continue
                ans *= nums[j]
            output.append(ans)
        
        return output
        