# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


# preorder: root left right
# inorder: left root right
# 1 2 3 4
#        1
#    2       3
#  5  6   10   4
# inorder: 5 2 6 1 10 3 4              
# preorder: 1 2 5 6 3 10 4
# all the preorder nodes are "center"

# pre and post refer to the position of the center node
# in preorder, center node comes first
# in postorder, center node comes last

# inorder traversal, left tree nodes are left of the center node
# right tree nodes are right of the center node
class Solution:
    # preorder=[1,2,3,4]
    # inorder=[2,1,3,4]
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        hash_map = {}
        preidx = 0
        
        for i, e in enumerate(inorder):
            hash_map[e] = i
        
        def dfs(l, r):
            nonlocal hash_map, preidx
            print('l',l,'r',r,l > r)

            if l > r:
                return None
            
            root = TreeNode(preorder[preidx])
            preidx += 1
            mid = hash_map[root.val]

            root.left = dfs(l, mid-1)
            root.right = dfs(mid+1, r)

            return root

        return dfs(0, len(inorder)-1)

    def buildTreeNsquared(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not inorder or not preorder:
            return None

        root = TreeNode(preorder[0])
        idx = inorder.index(root.val)

        root.left = self.buildTree(preorder[1:idx+1],inorder[:idx])
        root.right = self.buildTree(preorder[idx+1:],inorder[idx+1:])

        return root
        # time: n squared
        # space: n

        

