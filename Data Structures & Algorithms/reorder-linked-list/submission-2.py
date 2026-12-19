# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # divide the list into two halves
        # use slow and fast pointer to get to midpoint
        # reverse the second half
        # merge first half and second half

        slow = head
        fast = head

        # 1 2 3
        # 1 2
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        # slow is the midpoint

        # reverse starting from slow
        # 1 2 3
        prev = None
        while slow:
            tmp = slow.next
            slow.next = prev
            prev = slow
            slow = tmp

        l1 = head
        l2 = prev

        # merge l1 and l2
        # l1: 1 2
        # l2: 3 4
        use_l1 = True
        while l1 and l2:
            if use_l1:
                tmp = l1.next
                l1.next = l2
                l1 = tmp
                use_l1 = False
            else:
                tmp = l2.next
                l2.next = l1
                l2 = tmp
                use_l1 = True
        
        if l1:
            l1.next = None
        elif l2:
            l2.next = None


    def reorderListLinear(self, head: Optional[ListNode]) -> None:
        # iterate over linked list
        # store in list
        ll = []
        cur = head
        while cur:
            ll.append(cur)
            cur = cur.next
        
        print([n.val for n in ll])

        l = 0
        r = len(ll) - 1
        use_left = True

        while l < r:
            print('l',l,'r',r)
            if use_left:
                ll[l].next = ll[r]
                l += 1
                use_left = False
            else:
                ll[r].next = ll[l]
                r -= 1
                use_left = True
        
        ll[l].next = None
        # space: n
        # time: n

