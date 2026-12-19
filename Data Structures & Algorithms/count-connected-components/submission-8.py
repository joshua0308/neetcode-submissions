class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # parent list
        parent = [i for i in range(n)]
        print('parent', parent)
        def find_root(x):
            if x == parent[x]:
                return x
            return find_root(parent[x])

        def union(x,y):
            x_root = find_root(x)
            y_root = find_root(y)
            print('x_root',x_root)
            print('y_root',y_root)
            if x_root != y_root:
                parent[x_root] = y_root
                return 1
            
            return 0

        count = n
        for a, b in edges:
            print('count',count)
            count -= union(a,b)
        
        return count

    def countComponentsDFS(self, n: int, edges: List[List[int]]) -> int:
        # max: n
        # min: 1        
        adj = {}

        # time: # of nodes
        # space: nodes + edges
        for i in range(n):
            adj[i] = []

        # time: # of nodes + edges
        # edges bc we iterate over edges inside dfs
        # nodes bc we visit each node
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        def dfs(node):
            if node in visit:
                return
            
            visit.add(node)

            for nei in adj[node]:
                dfs(nei)

        visit = set()
        count = 0

        for node in adj:
            if node not in visit:
                count += 1
                dfs(node)

        return count