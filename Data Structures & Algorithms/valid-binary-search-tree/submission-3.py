# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode], lower=-math.inf, upper=math.inf) -> bool:
        if root is None:
            return True
        
        if root.val <= lower or root.val >= upper:
            return False
        


        left_valid = self.isValidBST(root.left, lower, root.val)
        right_valid = self.isValidBST(root.right, root.val, upper)
        
        return left_valid and right_valid

        

        