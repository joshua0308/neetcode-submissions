# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root and not subRoot:
            return True
        
        if not root or not subRoot:
            return False
        
        if root.val == subRoot.val:
            if self.isSameTree(root, subRoot):
                return True
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def isSubtreeDFS(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # traverse tree
        # find node with same value as subroot
        # compare if the trees are same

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
                if self.isSameTree(node, subRoot) == True:
                    return True
            
            stack.append(node.left)
            stack.append(node.right)
        
        return False
        # time: m * n
        # space: m + n

    def isSameTree(self, p, q):
        if not p and not q:
            return True
        if not p or not q:
            return False
        if p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)


        