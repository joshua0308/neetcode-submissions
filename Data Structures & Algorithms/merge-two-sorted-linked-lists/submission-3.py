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
        
        l = []
        while list1:
            l.append(list1.val)
            list1 = list1.next
        
        while list2:
            l.append(list2.val)
            list2 = list2.next

        l.sort()

        new_list = []
        for i in range(len(l)-1, -1, -1):
            l[i] = ListNode(val=l[i])
            if i < len(l) - 1:
                l[i].next = l[i+1]

        # for val in l:
        #     new_list.append(ListNode(val=val))

        # for i in range(len(new_list) - 1):
        #     new_list[i].next = new_list[i+1]
        
        return l[0]

