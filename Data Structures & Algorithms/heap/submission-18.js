class MinHeap {
    constructor() {
        // initialize array that will have the complete binary tree
        this.heap = [0];
    }

    /**
     * @param {number} val
     * @return {void}
     */
    push(val) {
        this.heap.push(val);
        // sort binary tree
        // bubble up val until parent node is smaller than children
        // parent is idx / 2
        let cur = this.heap.length-1;
        let parent = Math.floor(cur/2);
        while (parent>0) {
            if (this.heap[parent]<this.heap[cur]) {
                break;
            }
            let tmp = this.heap[parent];
            this.heap[parent] = this.heap[cur];
            this.heap[cur] = tmp;
            cur = parent;
            parent = Math.floor(cur/2);
        }
    }

    /**
     * @return {number}
     */
    pop() {
        // console.log({op:'pop',heap:this.heap})
        if (this.heap.length <= 1) {
            return -1;
        }

        if (this.heap.length === 2) {
            let res = this.heap.pop();
            return res;
        }

        let min = this.heap[1];
        this.heap[1] = this.heap.pop();
        let cur = 1;
        // if (!this.heap[cur]) {
        //     console.log({heap:this.heap[1],msg:'cur is undefined'})
        // }
        // if cur val is greater than left or right, replace and continue
        while (2*cur<this.heap.length) {
            let left = cur*2;
            let right = cur*2+1;
            let swap = left;
            
            if (left >= this.heap.length && right >= this.heap.length) {
                break;
            }
            if (left>=this.heap.length) {
                swap = right;
            } else if (right>=this.heap.length) {
                swap = left;
            } else if (this.heap[left] < this.heap[right]) {
                swap = left;
            } else {
                swap = right;
            }

            if (this.heap[swap] > this.heap[cur]) {
                break;
            }
            // console.log({cur,swap})
            let tmp = this.heap[swap];
            this.heap[swap] = this.heap[cur];
            this.heap[cur] = tmp;
            cur = swap;
        }

        return min;
    }

    /**
     * @return {number}
     */
    top() {
        return this.heap.length > 1 ? this.heap[1] : -1;
    }

    /**
     * @param {number[]} nums
     * @return {void}
     */
    heapify(nums) {
        this.heap = [0];
        // push nums one by one
        // time: n log n
        // for (let num of nums) {
        //     this.push(num)
        // }
        // we can do in linear time
        // instead of pushing up, push down from mid point in array
        this.heap = this.heap.concat(nums);
        // starting at mid point
        let mid = Math.floor(this.heap.length / 2);
        for (let i=mid; i>0; i--) {
            // push el down
            let cur = i;
            console.log({i,heap:this.heap})
            while (this.heap[2*cur] !== undefined) {
                let left = cur * 2;
                let right = cur * 2 + 1;
                let swap = left;
                // select the lesser of left and right
                if (this.heap[right] === undefined) {
                    swap = left;
                } else if (this.heap[left] === undefined) {
                    swap = right;
                } else if (this.heap[right] < this.heap[left]) {
                    swap = right;
                } else {
                    swap = left;
                }
                // console.log({swap,left,right})

                if (this.heap[swap] > this.heap[cur]) {
                    break;
                }

                let tmp = this.heap[swap];
                this.heap[swap] = this.heap[cur];
                this.heap[cur] = tmp;
                cur = swap;
            }
        }
        // console.log(this.heap)
    }
}
