# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # what does leading zero mean?
        # there is a carry
        res = l2
        carry = 0
        prev = None

        while l1 and l2:
            # add the numbers
            # we can add to one of the lists
            sum = l1.val + l2.val + carry
            carry = 1 if sum >= 10 else 0
            l2.val = sum % 10

            prev = l2
            l1 = l1.next
            l2 = l2.next

        # 1 2
        # 4
        if l1:
            prev.next = l1
            while l1:
                print('l1.val', l1.val, carry)
                sum = l1.val + carry
                carry = 1 if sum >= 10 else 0
                l1.val = sum % 10
                prev = l1
                l1 = l1.next
            if carry:
                print('carry',carry)
                prev.next = ListNode(1)
            return res
        
        if l2:
            while l2:
                sum = l2.val + carry
                carry = 1 if sum >= 10 else 0
                l2.val = sum % 10
                prev = l2
                l2 = l2.next
            
            if carry:
                prev.next = ListNode(1)
            return res
            

        if carry:
            print('carry',carry)
            prev.next = ListNode(1)
        
        return res
        

        


        