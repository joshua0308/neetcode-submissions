# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 0
        res = None

        cur = root
        stack = []

        while cur or stack:
            while cur:
                stack.append(cur)
                cur = cur.left
            
            cur = stack.pop()
            count += 1
            if count == k:
                return cur.val
            
            cur = cur.right
        # time: linear
        # space: linear


    def kthSmallestRecursive(self, root: Optional[TreeNode], k: int) -> int:
        count = 0
        kth = None

        def traverse(node):
            nonlocal count, kth
            if node is None:
                return
            # visit left
            traverse(node.left)

            # center
            count += 1
            if k == count:
                kth = node.val
                return

            # visit right
            traverse(node.right)
        
        traverse(root)
        return kth