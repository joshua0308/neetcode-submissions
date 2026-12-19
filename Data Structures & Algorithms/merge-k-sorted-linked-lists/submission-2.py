# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # make a pair every time and merge them
        # merge sort
        if len(lists) == 0:
            return None
        elif len(lists) == 1:
            return lists[0]
        
        while len(lists) > 1:
            merged_list = []
            for i in range(0, len(lists), 2):
                print(i)
                merged = self.mergeTwo(lists[i], lists[i+1] if i+1 < len(lists) else None)
                merged_list.append(merged)
            lists = merged_list
        return lists[0]




    def mergeKListsInOrder(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # merge two lists
        # [list1, list2, list3 l4]
        # merge(l1, l2)
        # merge(res, l3)
        # merge(res, l4)
        if len(lists) == 0:
            return None
        elif len(lists) == 1:
            return lists[0]

        merged = lists[0]
        for i in range(1, len(lists)):
            merged = self.mergeTwo(merged, lists[i])

        return merged

    def mergeTwo(self, l1, l2):
        if not l1:
            return l2
        elif not l2:
            return l1
        # [1,2] [1,3,5]
        dummy = ListNode()
        cur = dummy

        while l1 and l2:
            if l1.val < l2.val:
                cur.next = l1
                l1 = l1.next
            else:
                cur.next = l2
                l2 = l2.next
            
            cur = cur.next
        
        if l2:
            cur.next = l2
        else:
            cur.next = l1
        
        return dummy.next