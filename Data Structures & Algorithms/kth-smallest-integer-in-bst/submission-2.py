# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        vals = []
        count = 0
        kth = None

        def traverse(node):
            nonlocal count, kth
            if node is None:
                return
            # visit left
            traverse(node.left)
            if kth is not None:
                return kth
            # center
            count += 1
            print(count, node.val)
            if k == count:
                kth = node.val
                return kth
            # visit right
            traverse(node.right)
            if kth is not None:
                return kth
        
        return traverse(root)