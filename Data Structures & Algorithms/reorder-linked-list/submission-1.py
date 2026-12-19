# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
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
        
        # if use_left:
        ll[l].next = None
        # space: n
        # time: n

