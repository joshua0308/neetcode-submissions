# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # what is the last node? when next is None
        # visit each node, assign next to prev
        # need reference to both prev and next
        # before we assign next to prev, we need to save reference to original next
        # time: linear
        # space: constant
        prev = None
        cur = head

        while cur:
            tmp = cur.next
            cur.next = prev
            prev = cur
            cur = tmp

        return prev

    def reverseListRecursive(self, head: Optional[ListNode]):
        # reverse the remaining list
        # recursively get to the end and start reversing as you come up
        if not head:
            return None
        
        if not head.next:
            return head
        
        new_head = head
        new_head = self.reverseList(head.next)
        head.next.next = head
        head.next = None
    
        return new_head