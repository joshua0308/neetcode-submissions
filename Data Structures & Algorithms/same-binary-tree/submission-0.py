# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # base case:
        # return false if only one is none
        # return false if values are different
        # return true if they are both none
        if p is None and q is not None:
            return False
        if p is not None and q is None:
            return False
        if p is None and q is None:
            return True
        if p.val != q.val:
            return False


        # return isSameTree(p.left, q.left) and isSameTree(p.right, q.right)
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)