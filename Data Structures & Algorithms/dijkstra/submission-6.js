/**
 * const PriorityQueue = require('priority-queue-js');
 */

class Solution {
    /**
     * @param {number} n
     * @param {number[][]} edges
     * @param {number} src
     * @returns {Object}
     */
    shortestPath(n, edges, src) {
        // initialize shortest for every node
        // mark every path as infinity
        // mark src as 0
        let shortest = new Map();
        let adj = new Map();

        for (let i=0; i<n; i++) {
            // shortest.set(i,Infinity)
            shortest.set(i,-1)
            adj.set(i,[])
        }

        // iterate over edges to create adj map
        for (let [u,v,w] of edges) {
            adj.get(u).push([v,w])
        }
        
        // push src to min heap
        let minHeap = new PriorityQueue((a,b) => a.distance - b.distance);
        minHeap.push({node:src, distance:0});

        // while min heap size > 0
        // pop from min heap
        // update shortest if less than recorded cost
        // add each edge to heap (distance should be current distance + edge weight)
        // then remove edge from adj map 
        while (minHeap.size() > 0) {
            let e = minHeap.pop();

            // the first entry that records the path for each node is guaranteed to be shortest
            // so instead of comparing the distance every time, once it is recorded, we can ignore
            // if (e.distance < shortest.get(e.node)) {
            if (shortest.get(e.node) === -1) {
                shortest.set(e.node,e.distance)
            }

            while (adj.get(e.node).length > 0) {
                let [target,weight] = adj.get(e.node).pop();
                minHeap.push({node:target,distance:e.distance+weight})
            }
        }

        // iterate over shortest, if inifinity, update to -1
        // for (let key of shortest.keys()) {
        //     if (shortest.get(key) === Infinity) {
        //         shortest.set(key,-1)
        //     }
        // }

        return Object.fromEntries(shortest)
    }
}
