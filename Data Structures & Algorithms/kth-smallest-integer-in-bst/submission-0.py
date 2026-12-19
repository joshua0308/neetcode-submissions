# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        vals = []
        def traverse(node):
            if node is None:
                return
            # visit left
            traverse(node.left)
            # center
            vals.append(node.val)
            # visit right
            traverse(node.right)
        
        traverse(root)
        return vals[k-1]