# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # get to the dividing node
        # small, big
        # if small <= node.val and big >= node.val
        # if small is node or in left side
        # if big is node or in right side
        # return node
        small, big = (p, q) if p.val < q.val else (q, p)
        
        # iterate over bst
        # if both are less than node.val, go left
        # if both are greater than node.val, go right
        # else, return node

        stack = [root]
        while len(stack) > 0:
            node = stack.pop()
            print(node.val)
            if node.val < small.val and node.val < big.val:
                stack.append(node.right)
            elif node.val > small.val and node.val > big.val:
                stack.append(node.left)
            else:
                return node

        