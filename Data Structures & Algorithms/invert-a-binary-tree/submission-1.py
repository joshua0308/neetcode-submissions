# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # if none, return
        # if left, invert left
        # if right, invert right
        # tmp = self.left
        # self.left = right
        # self.right = tmp
        # return self
        # [2,1,3]
        if root is None:
            return None
        
        self.invertTree(root.left)
        self.invertTree(root.right)

        # tmp = root.left
        # root.left = root.right
        # root.right = tmp
        root.left, root.right = root.right, root.left
        return root
        # time: # of nodes
        # space: # of nodes
        

        