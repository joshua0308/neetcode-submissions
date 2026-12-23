class LRUCache {
    /**
     * @param {number} capacity
     */
    constructor(capacity) {
        // key value
        // fixed size
        // if size exceeds, oldest gets kicked out
        // get and put updates the order
        this.cap = capacity;
        this.size = 0;
        this.storage = new Map();
        this.order = [];
    }

    /**
     * @param {number} key
     * @return {number}
     */
    get(key) {
        if (this.storage.has(key)) {
            this.touch(key);
            return this.storage.get(key);
        }
        return -1;
    }

    touch(key) {
        // [a, b, c, d]
        // console.log({op:'touch before',key,order:this.order})
        const idx = this.order.indexOf(key);
        if (idx === -1) {
            this.order.unshift(key);
            // console.log({op:'touch -1',key,order:this.order})
            return;
        }
        for (let i=idx; i>0; i--) {
            this.order[i]=this.order[i-1];
        }
        this.order[0]=key;
        // console.log({op:'touch',key,idx,order:this.order})
    }

    /**
     * @param {number} key
     * @param {number} value
     * @return {void}
     */
    put(key, value) {
        this.touch(key);
        if (this.storage.has(key)) {
            this.storage.set(key, value)
        } else {
            this.storage.set(key, value);
            // console.log({key,value,order:this.order})
            while (this.order.length > this.cap) {
                const del = this.order.pop();
                this.storage.delete(del)
                // console.log({del,storage:this.storage})
            }
        }
    }
}
