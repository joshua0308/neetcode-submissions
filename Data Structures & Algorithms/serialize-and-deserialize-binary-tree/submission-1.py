# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        # preorder
        arr = []

        def dfs(node):
            if not node:
                arr.append("N")
                return
            
            arr.append(str(node.val))

            dfs(node.left)
            dfs(node.right)
        
        dfs(root)

        res = ','.join(arr)
        print(res)
        return res

    def deserialize(self, data: str) -> Optional[TreeNode]:
        # preorder
        if data == "":
            return None
        
        vals = data.split(',')

        idx = 0
        def dfs():
            nonlocal idx
            if vals[idx] == "N":
                return None
            
            node = TreeNode(vals[idx])
            idx += 1
            node.left = dfs()
            idx += 1
            node.right = dfs()

            return node

        return dfs()

    # Encodes a tree to a single string.
    def serializeBFS(self, root: Optional[TreeNode]) -> str:
        # level order
        if root is None:
            return ''

        arr = []
        queue = deque([root])
        while queue:
            node = queue.popleft();
            if node:
                arr.append(str(node.val));
                queue.append(node.left);
                queue.append(node.right);
            else:
                arr.append("None");
        
        res = ','.join(arr)
        return res
            
    # Decodes your encoded data to tree.
    def deserializeBFS(self, data: str) -> Optional[TreeNode]:
        # [1,2,3,null,null,4,5]
        return

