# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # edge case
        # if root is none, return none

        # use deque to traverse the tree
        if root is None:
            return []
        
        res = []

        queue = deque([root])
        while len(queue):
            level = []
            level_length = len(queue)
            for i in range(level_length):
                node = queue.popleft()
                if node:
                    level.append(node.val)
                    queue.append(node.left)
                    queue.append(node.right)
            if level:
                res.append(level)
        return res







