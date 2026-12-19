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
        # recursive
        # max depth of left and right
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
        # time: # of nodes
        # space: # of nodes (worst case)
        # space (best case): log n
        # At any given time, the call stack holds only the function calls
        # for a single path down the tree, not all nodes at once.
        # The stack only goes log n deep at any moment


    def maxDepthBFS(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        
        # bfs
        queue = deque()
        queue.append(root)
        depth = 0
        while len(queue) > 0:
            # increment depth
            depth += 1
            # iterate over queue and add left and right
            # len(queue) contains the level
            for i in range(len(queue)):
                node = queue.popleft()
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        
        return depth
        # time: # of nodes
        # space: # of nodes


        