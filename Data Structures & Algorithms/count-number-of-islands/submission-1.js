class Solution {
    /**
     * @param {character[][]} grid
     * @return {number}
     */
    numIslands(grid) {
        // iterate the grid
        // traverse when we hit land
        // continue to all connected land
        // mark it as visited so we don't double count
        // increment island count
        let res = 0;
        let visited = new Set();

        function dfs(i,j) {
            // if out of bounds, exit
            // if water, exit
            // if visited, exit
            if (i<0 || i>=grid.length) {
                return;
            }
            if (j<0 || j>=grid[0].length) {
                return;
            }
            if (visited.has(`${i},${j}`)) {
                return;
            }
            if (grid[i][j] !== "1") {
                return;
            }

            // mark as visited
            visited.add(`${i},${j}`)
            // visit neighbors
            let neighbors = [[i+1,j],[i-1,j],[i,j+1],[i,j-1]]
            for (let nei of neighbors) {
                dfs(nei[0],nei[1])
            }
        }

        for (let i=0; i<grid.length; i++) {
            for (let j=0; j<grid[0].length; j++) {
                if (grid[i][j]==='1' && !visited.has(`${i},${j}`)) {
                    res++;
                    // traverse
                    dfs(i,j)
                }
            }
        }

        return res;
        // time: m * n (each cell is only visited once)
        // space: m * n for the visited set and also the worse recursion stack depth is m * n if every cell is a land
        // note: you can use the input grid to mark the visited cells
    }
}
