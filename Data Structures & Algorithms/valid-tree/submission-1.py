class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # input:    list of undirected edges
        # output:   boolean
        # what is a valid tree?
        # - no cycle
        # - every node should be connected
        # 1. create adj list
        # 2. traverse the graph
        # 3. mark visited nodes
        # 4. if visiting a node that is already visited, return false
        # 5. once traversal ends, if # visited = # nodes, return true

        adj = defaultdict(list)
        for edge in edges:
            a, b = edge
            adj[a].append(b)
            adj[b].append(a)

        print(adj)

        def dfs(i, par):
            if i in visited:
                return False
            
            visited.add(i)

            neis = adj[i]
            for nei in neis:
                if nei == par:
                    continue
                if not dfs(nei, i):
                    return False
            
            return True

        visited = set()
        is_valid = dfs(0, -1)

        if not is_valid:
            return False
        
        return len(visited) == n

        
            
    