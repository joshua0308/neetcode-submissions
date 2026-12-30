class Solution {
    /**
     * @param {number[][]} heightMap
     * @return {number}
     */
    trapRainWater(heightMap) {
        let rows = heightMap.length;
        let cols = heightMap[0].length;
        // init min heap
        let heap = new MinHeap()
        // init visited grid
        let visit = Array.from({length:rows},() => new Array(cols).fill(false))
        // push all outer boundary cells to heap
        // r,c,height
        // init trapped water to 0
        for (let i=0; i<rows; i++) {
            for (let j=0; j<cols; j++) {
                if (i===0 || i===rows-1 || j===0 || j===cols-1) {
                    visit[i][j]=true;
                    heap.push([heightMap[i][j],i,j])
                }
            }
        }

        let trapped = 0;

        // while heap is not empty
        while (heap.size) {
            let [h,r,c] = heap.pop()
            let neis = [[r+1,c],[r-1,c],[r,c+1],[r,c-1]]
            for (let [nr,nc] of neis) {
                if (nr<0||nc<0||nr>=rows||nc>=cols) {
                    continue;
                }
                if (visit[nr][nc]) {
                    continue;
                }
                visit[nr][nc]=true;
                trapped += Math.max(0, h - heightMap[nr][nc])
                heap.push([Math.max(h, heightMap[nr][nc]),nr,nc])
            }
        }
        return trapped;
        // pop cell with smallest height
        // for each neighbor, add Math.max(0, h - heightMap[nr][nc]) to trappedWater
        // insert [nr, nc, Math.max(h, heightMap[nr][nc])] into the heap
        // mark neighbors visited
    }

    trapRainWaterFirstAttempt(heightMap) {
        // this approach computes the prefix/suffix maximum along the 4 edges but doesn't work because it does not account for water leaking through winding paths.
        let rows = heightMap.length;
        let cols = heightMap[0].length;

        if (rows <= 2 || cols <= 2) {
            return 0;
        }

        let top = Array.from({length:rows}, () => new Array(cols).fill(0))
        let left = Array.from({length:rows}, () => new Array(cols).fill(0))
        let right = Array.from({length:rows}, () => new Array(cols).fill(0))
        let bottom = Array.from({length:rows}, () => new Array(cols).fill(0))

        for (let i=0; i<rows; i++) {
            for (let j=0; j<cols; j++) {
                if (i===0) {
                    top[i][j] = heightMap[i][j];
                } else {
                    top[i][j] = Math.max(top[i-1][j],heightMap[i][j])
                }
            }
        }

        for (let i=rows-1; i>=0; i--) {
            for (let j=0; j<cols; j++) {
                if (i===rows-1) {
                    bottom[i][j] = heightMap[i][j]
                } else {
                    bottom[i][j] = Math.max(bottom[i+1][j],heightMap[i][j])
                }
            }
        }

        for (let j=0; j<cols; j++) {
            for (let i=0; i<rows; i++) {
                if (j===0) {
                    left[i][j] = heightMap[i][j];
                } else {
                    left[i][j] = Math.max(left[i][j-1], heightMap[i][j])
                }
            }
        }

        for (let j=cols-1; j>=0; j--) {
            for (let i=0; i<rows; i++) {
                if (j===cols-1) {
                    right[i][j] = heightMap[i][j];
                } else {
                    right[i][j] = Math.max(right[i][j+1], heightMap[i][j])
                }
            }
        }

        let water = 0;
        for (let i=1; i<rows-1; i++) {
            for (let j=1; j<cols-1; j++) {
                let min = Math.min(top[i][j],bottom[i][j],left[i][j],right[i][j]);
                let height = heightMap[i][j]
                console.log({min,height,i,j})
                water += Math.max(0,min-height)
            }
        }
        
        console.log({top,bottom,left,right})
        return water
    }
}

class MinHeap {
    constructor() {
        this.heap = [];
    }

    push(item) {
        this.heap.push(item);
        let i = this.heap.length - 1;
        while (i > 0) {
            const p = (i - 1) >> 1;
            if (this.heap[p][0] <= this.heap[i][0]) break;
            [this.heap[p], this.heap[i]] = [this.heap[i], this.heap[p]];
            i = p;
        }
    }

    pop() {
        const top = this.heap[0];
        const last = this.heap.pop();
        if (this.heap.length > 0) {
            this.heap[0] = last;
            let i = 0;
            const len = this.heap.length;
            while (true) {
                let smallest = i;
                const l = 2 * i + 1;
                const r = 2 * i + 2;
                if (l < len && this.heap[l][0] < this.heap[smallest][0]) smallest = l;
                if (r < len && this.heap[r][0] < this.heap[smallest][0]) smallest = r;
                if (smallest === i) break;
                [this.heap[i], this.heap[smallest]] = [this.heap[smallest], this.heap[i]];
                i = smallest;
            }
        }
        return top;
    }

    get size() {
        return this.heap.length;
    }
}
