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
        // we actually don't need to record visited cell because we only move right and left
        let map = new Map();

        function dfs(i,j) {
            const key = `${i},${j}`;
            // base case
            // if out of bounds, return 0 (don't count)
            if (i<0 || j<0 || i>=m || j>=n) {
                return 0
            }
            // if at the end, return 1 (count as unique path)
            if (i===m-1 && j===n-1) {
                return 1
            }
            if (map.has(key)) {
                return map.get(key)
            }

            let res = 0;
            // visit neighbors
            for (const [newI,newJ] of [[i+1,j],[i,j+1]]) {
                res += dfs(newI,newJ)
            }

            map.set(key, res);
            return res;
        }

        return dfs(0,0)
    }
}
