class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # max: n
        # min: 1
        
        # 0
        #1 2
        # nodes: 0, 1, 2
        # Can you think of an algorithm to add the edges between the nodes?
        # what do you mean by adding edges? adjacency list? but this is undirected. we can still do it.
        adj = {}

        # time: # of nodes
        # space: nodes + edges
        for i in range(n):
            adj[i] = []

        # time: # of edges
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

        # iterate over adj list
        # each time we enter, increment count
        # once visited, add to set
        for node in adj:
            if node not in visit:
                count += 1
                dfs(node)

            
        return count
        

        #   0
        #  1
        # 2
        # 3

        # 4
        # 5