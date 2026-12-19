class MinHeap:
    
    def __init__(self):
        self.arr = [None]
        

    def push(self, val: int) -> None:
        self.arr.append(val)

        pos = len(self.arr) - 1
        parent = pos // 2
        # if less than parent, swap
        while pos > 1 and val < self.arr[parent]:
            tmp = self.arr[parent]
            self.arr[parent] = val
            self.arr[pos] = tmp
            pos = parent
            parent = pos // 2


    def bubble_down(self, pos):
        val = self.arr[pos]

        while pos*2 < len(self.arr):
            left_pos = pos*2
            right_pos = pos*2+1

            has_left = len(self.arr) > left_pos
            has_right = len(self.arr) > right_pos

            if not has_left and not has_right:
                break

            # if only have left child, compare with left child
            # if left child is smaller, swap with left child
            # else append to arr
            # break
            if has_left and not has_right:
                left_val = self.arr[left_pos]

                if self.arr[left_pos] < val:
                    self.arr[pos] = left_val
                    self.arr[left_pos] = val
                    break
                else:
                    break
                

            # if both child exist
            # if both child are greater, break
            # check which child is smaller
            # swap with smaller child
            if has_left and has_right:
                left_val = self.arr[left_pos]
                right_val = self.arr[right_pos]

                if left_val > val and right_val > val:
                    break
                if left_val < right_val:
                    self.arr[pos] = left_val
                    self.arr[left_pos] = val
                    pos = left_pos
                else:
                    self.arr[pos] = right_val
                    self.arr[right_pos] = val
                    pos = right_pos


    def pop(self) -> int:
        # pop, then bring last el to top
        # then bubble down
        # while val is greater than left and right, swap with smaller child
        if len(self.arr) == 1:
            return -1
        
        if len(self.arr) == 2:
            return self.arr.pop()

        min = self.arr[1]
        self.arr[1] = self.arr.pop()
        self.bubble_down(1)

        return min
        

    def top(self) -> int:
        if len(self.arr) == 1:
            return -1
        
        return self.arr[1]
        

    def heapify(self, nums: List[int]) -> None:
        self.arr = [None] + nums

        # for num in nums:
        #     self.push(num)
        for i in reversed(range(1, len(self.arr) // 2 + 1)):
            self.bubble_down(i)

        
        