# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # brute force
        # iterate both lists and store them in a new list
        # sort the list
        # convert the list back to linked list
        # return the head
        if not list1 and not list2:
            return None
        
        values = []
        while list1:
            values.append(list1.val)
            list1 = list1.next
        
        while list2:
            values.append(list2.val)
            list2 = list2.next

        values.sort()

        new_list = []
        for i in range(len(values)-1, -1, -1):
            values[i] = ListNode(val=values[i])
            if i < len(values) - 1:
                values[i].next = values[i+1]
        
        return values[0]

