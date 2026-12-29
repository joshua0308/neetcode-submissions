class Solution {
    /**
     * @param {number[][]} grid
     * @returns {number}
     */
    countPaths(grid) {
        // start from top left and end at bottom right
        // you cannot travel to 1, this is a deadend
        // you can only up,down,left,right
        // cannot visit same cell twice
        // check input
        let rows = grid.length;
        let cols = grid[0].length;
        let visit = new Set();

        // memo does not work because each path has diff unique count
        // let memo = new Map();

        // traverse dfs
        function dfs(i,j) {
            const key = `${i},${j}`;
            // base case
            // if out of bounds, return 0
            if (i<0 || j<0 || i>=rows || j>=cols) {
                return 0;
            }
            // if rock ("1"), return 0
            if (grid[i][j] === 1) {
                return 0;
            }
            // if visited, return 0
            if (visit.has(key)) {
                return 0;
            }
            // return already computed count
            // if (memo.has(key)) {
            //     console.log({msg:'memo',key,count:memo.get(key)})
            //     return memo.get(key);
            // }
            // if end, return 1
            if (i===rows-1 && j===cols-1) {
                return 1;
            }

            // add cell to visit
            visit.add(key);

            // visit neighbors
            let count = 0;
            let neighbors = [[i+1,j],[i-1,j],[i,j+1],[i,j-1]];

            for (const [newI, newJ] of neighbors) {
                // add paths from neighbors
                count += dfs(newI, newJ);
            }

            // remove cell from visit
            visit.delete(key);

            // memo.set(key, count);
            // console.log({key,count})
            return count;
        }

        return dfs(0,0);
        // time: 4^(m*n)
        // space: m*n
    }
}
