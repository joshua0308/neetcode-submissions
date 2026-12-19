# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # recursive
        if not list1 and not list2:
            return None
        if not list1:
            return list2
        if not list2:
            return list1
        if list1.val < list2.val:
            list1.next = self.mergeTwoLists(list1.next, list2)
            return list1
        else:
            list2.next = self.mergeTwoLists(list1, list2.next)
            return list2
        


    def mergeTwoListsIterative(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 and not list2:
            return None

        dummy = ListNode()
        head = dummy
        while list1 and list2:
            if list1.val < list2.val:
                tmp = list1.next
                dummy.next = list1
                list1 = tmp
            else:
                tmp = list2.next
                dummy.next = list2
                list2 = tmp
            
            dummy = dummy.next
        
        # if we finish iterating either list1 or list2,
        # it means that all the numbers in the remaining list are greater
        if list1:
            dummy.next = list1
        elif list2:
            dummy.next = list2
        
        return head.next
        # time: list1 + list2
        # space: constant
            


    def mergeTwoListsBruteForce(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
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
        # time: n log n where n = len(list1) + len(list2)
        # space: n where n = len(list1) + len(list2)

