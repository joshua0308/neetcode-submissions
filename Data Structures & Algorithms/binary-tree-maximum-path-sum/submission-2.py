# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # global max
        res = root.val

        # traverse tree
        # res = max(res, left max + node.val + right max)
        def dfs(node):
            nonlocal res
            if node is None:
                return 0
            
            left = max(dfs(node.left), 0)
            right =  max(dfs(node.right), 0)
            max_path = left + right + node.val
            # print(node.val, left, right)
            res = max(max_path, res)

            # if left > right:
            #     return node.val + left
            # else:
            #     return node.val + right
            return node.val + max(left, right)
        
        dfs(root)
        return res

        # time: n
        # space: n

        