class Solution {
    /**
     * @param {number[][]} heights
     * @return {number}
     */
    minimumEffortPath(heights) {
        // for each path, effort is the max abs diff between two cells (going up or down costs effort equally)
        // you can move in 4 directions

        // do i need a visit set for each path?
        // shortest cost for each cell is the visited set

        // init shortest. map.
        // init min heap for dijkstra algo.
        // push 0,0.
        let rows = heights.length;
        let cols = heights[0].length;
        let shortest = Array.from({length:rows}, () => new Array(cols).fill(-1))
        let heap = new PriorityQueue((a,b) => a.cost-b.cost);
        // console.log({heap})

        heap.push({r:0,c:0,cost:0})
        // while heap size > 0
        while (heap.size() > 0) {
            let {r,c,cost} = heap.pop();
            if (shortest[r][c] === -1) {
                shortest[r][c] = cost;
            }
            if (r===rows-1 && c===cols-1) {
                return cost;
            }
            let neis = [[r+1,c],[r-1,c],[r,c+1],[r,c-1]]
            for (let [newR,newC] of neis) {
                if (newR<0 || newC<0 || newR>=rows || newC>=cols) {
                    continue;
                }
                if (shortest[newR][newC]!==-1) {
                    continue;
                }
                heap.push({r:newR,c:newC,cost:Math.max(cost,Math.abs(heights[r][c]-heights[newR][newC]))})
            }
        }
        // pop from heap
        // set shortest if not already there
        // if this is the end, return
        // add edges that are not in shortest to the heap or in bounds
        // when adding, the cost should be the max of prev cost OR diff between current cell and neighbor cell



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
