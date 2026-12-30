class Solution {
    /**
     * @param {number[][]} heights
     * @return {number}
     */
    minimumEffortPath(heights) {
        // for each path, effort is the max abs diff between two cells (going up or down costs effort equally)
        // you can move in 4 directions

        // do i need a visit set for each path?
        // no - shortest cost for each cell is the visited set

        let rows = heights.length;
        let cols = heights[0].length;

        // init grid for recording shortest path for each cell
        let shortest = Array.from({length:rows}, () => new Array(cols).fill(-1))
        // init min heap for dijkstra algo
        let heap = new PriorityQueue((a,b) => a.cost-b.cost);

        // push starting position
        heap.push({r:0,c:0,cost:0})
        
        // while heap size > 0
        while (heap.size() > 0) {
            // pop from heap
            let {r,c,cost} = heap.pop();

            // if this is the end, return
            if (r===rows-1 && c===cols-1) {
                return cost;
            }
            // set shortest if not already there
            if (shortest[r][c] === -1) {
                shortest[r][c] = cost;
            }

            // add edges to the heap
            let neis = [[r+1,c],[r-1,c],[r,c+1],[r,c-1]]
            for (let [newR,newC] of neis) {
                // do not add out of bound edges
                if (newR<0 || newC<0 || newR>=rows || newC>=cols) {
                    continue;
                }
                //  do not add cells already visited
                if (shortest[newR][newC]!==-1) {
                    continue;
                }
                // when adding, the cost should be the max of prev cost OR diff between current cell and neighbor cell
                let newCost = Math.abs(heights[r][c]-heights[newR][newC])
                heap.push({r:newR,c:newC,cost:Math.max(cost,newCost)})
            }
        }
        // time: E log E - each edge can be added to the heap and each edge is push and popped
        // space: E - each edge can be addeded to the heap
        // where E is the number of edges which is also equal to 4V where v is the number of nodes (=m*n)
    }

    // time limit exceeded
    minimumEffortPathDFS(heights) {
        let visit = new Set();
        let rows = heights.length;
        let cols = heights[0].length;
        let res = Infinity;

        dfs(0,0);

        function dfs(i,j,effort=0) {
            // base case
            // if already visited, return
            if (visit.has(`${i},${j}`)) {
                return;
            }
            // if out of bounds, return
            if (i<0||j<0||i>=rows||j>=cols) {
                return;
            }
            // if we already found a path thats less, abandon path
            if (effort > res) {
                return;
            }

            if (i===rows-1&&j===cols-1) {
                res = Math.min(res,effort)
                return;
            }

            // mark cell as visited
            visit.add(`${i},${j}`)

            let neis = [[i+1,j],[i-1,j],[i,j+1],[i,j-1]]
            for (let nei of neis) {
                if (nei[0]>=0&&nei[1]>=0&&nei[0]<rows&&nei[1]<cols) {
                    let neieffort = Math.max(effort, Math.abs(heights[i][j]-heights[nei[0]][nei[1]]))
                    dfs(nei[0],nei[1],neieffort)
                }
            }

            // remove cell from visited
            visit.delete(`${i},${j}`)
        }

        return res;
    }
}
