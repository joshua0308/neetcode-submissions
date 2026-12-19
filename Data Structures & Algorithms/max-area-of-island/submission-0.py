class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # if 1, start counting the island
        # mark visited islands
        # keep a max count

        visited = set()

        def dfs(r, c):
            if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]):
                return 0

            if grid[r][c] == 0:
                return 0
            
            if (r,c) in visited:
                return 0
            
            visited.add((r,c))

            right = dfs(r, c+1)
            left = dfs(r, c-1)
            down = dfs(r+1, c)
            up = dfs(r-1, c)

            return 1 + right + left + down + up
            # if 0, exit
            # if visited, exit
            # mark as visited
            # visit neighbors

        max_count = 0
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                count = dfs(row, col)
                max_count = max(max_count, count)
        
        return max_count