class Solution {
    /**
     * @param {number} m
     * @param {number} n
     * @return {number}
     */
    uniquePaths(m, n) {
        // traverse graph
        // count as 1 if we can reach the end
        // we need to make sure we visit each path only once
        let visited = new Set();
        let map = new Map();
        function dfs(i,j) {
            const key = `${i},${j}`;
            // base case
            // if out of bounds, return 0 (don't count)
            if (i<0 || j<0 || i>=m || j>=n) {
                return 0
            }
            // if already visited, return 0
            if (visited.has(`${i},${j}`)) {
                return 0
            }
            // if at the end, return 1 (count as unique path)
            if (i===m-1 && j===n-1) {
                return 1
            }
            if (map.has(key)) {
                return map.get(key)
            }
            // mark as visited
            visited.add(`${i},${j}`)

            let res = 0;
            // visit neighbors
            for (const [newI,newJ] of [[i+1,j],[i,j+1]]) {
                res += dfs(newI,newJ)
            }

            // remove from visited
            visited.delete(`${i},${j}`)
            map.set(key, res);
            return res;
        }

        return dfs(0,0)
    }
}
