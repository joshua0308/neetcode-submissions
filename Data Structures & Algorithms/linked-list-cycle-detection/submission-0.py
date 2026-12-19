# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # add each node to the set
        # iterate over list
        # if node is in set, return false
        # else, add node to set
        # goto next node
        node_set = set()

        while head:
            print([item.val for item in node_set])
            if head in node_set:
                return True
            node_set.add(head)
            head = head.next

        return False
        