# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # traverse tree
        # find node with same value as subroot
        # compare if the trees are same
        
        def isSameTree(p, q):
            if not p and not q:
                return True
            if not p or not q:
                return False
            if p.val != q.val:
                return False
            return isSameTree(p.left, q.left) and isSameTree(p.right, q.right)

        # edge case
        if not root and not subRoot:
            return True
        
        if not root or not subRoot:
            return False
        
        stack = [root]
        while stack:
            node = stack.pop()
            if not node:
                continue

            if node.val == subRoot.val:
                if isSameTree(node, subRoot) == True:
                    return True
            
            stack.append(node.left)
            stack.append(node.right)
        
        return False

        