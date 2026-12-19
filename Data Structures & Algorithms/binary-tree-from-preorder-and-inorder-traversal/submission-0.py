# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # preorder: root left right
        # inorder: left root right
        # 1 2 3 4
        #        1
        #    2       3
        #  5  6   10   4
        # in order: 5 2 6 1 10 3 4
        #           l c r c l  c r                    
        # preorder: 1 2 5 6 3 10 4
        # all the preorder nodes are "center"

        # pre and post refer to the position of the center node
        # in preorder, center node comes first
        # in postorder, center node comes last

        # inorder traversal, left tree nodes are left of the center node
        # right tree nodes are right of the center node

        # how can we get the idx of root node in inorder?
        # root node is first element in preorder
        # use preorder to get idx of root in inorder
        # root divides to left and right tree
        print('inorder', inorder)
        print('preorder', preorder)
        if not inorder or not preorder:
            return None

        root = TreeNode(preorder[0])
        idx = inorder.index(root.val)
        print('root', root.val)
        print('idx', idx)

        root.left = self.buildTree(preorder[1:idx+1],inorder[:idx])
        root.right = self.buildTree(preorder[idx+1:],inorder[idx+1:])

        return root

        

