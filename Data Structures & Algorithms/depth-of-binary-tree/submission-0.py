# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        
        # bfs
        queue = [root]
        depth = 0
        while len(queue) > 0:
            # increment depth
            depth += 1
            level = []
            # iterate over queue and add left and right
            while len(queue) > 0:
                node = queue.pop()
                if node.left:
                    level.append(node.left)
                if node.right:
                    level.append(node.right)
            
            queue = level
        
        return depth


        