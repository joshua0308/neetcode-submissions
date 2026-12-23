class Node {
    constructor(key,val,prev=null,next=null) {
        this.key = key;
        this.val = val;
        this.prev = prev;
        this.next = next;
    }
}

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
        this.storage = new Map();
        this.size = 0;
        this.front = new Node();
        this.back = new Node();
        this.front.next = this.back;
        this.back.prev = this.front;
    }

    /**
     * @param {number} key
     * @return {number}
     */
    // time: n
    get(key) {
        // console.log({op:'get',key,storage:this.storage})
        if (this.storage.has(key)) {
            this.touch(key);
            return this.storage.get(key).val;
        }
        return -1;
    }

    // time: n where n is cap
    touch(key) {
        // set node to front
        const node = this.storage.get(key);

        // if node is new, doesn't have next and prev, set it in the front
        // if node is not new, remove itself from the link first
        if (node.prev && node.next) {
            node.prev.next = node.next;
            node.next.prev = node.prev;
        }

        let tmp = this.front.next;
        this.front.next = node;
        node.prev = this.front;

        node.next = tmp;
        tmp.prev = node;
    }

    /**
     * @param {number} key
     * @param {number} value
     * @return {void}
     */
    // time: n
    put(key, value) {
        // console.log({op:'put',key,storage:this.storage})
        if (this.storage.has(key)) {
            const node = this.storage.get(key)
            node.val = value;
            this.touch(key);
        } else {
            this.size++;
            this.storage.set(key, new Node(key,value));
            this.touch(key);
            while (this.size > this.cap) {
                let tmp = this.back.prev;
                // console.log({size:this.size,storage:this.storage,tmp:tmp.key})
                this.storage.delete(tmp.key);
                this.back.prev = this.back.prev.prev;
                this.back.prev.next = this.back;
                this.size--;
            }
        }
    }
    
}



class LRUCacheArray {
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
    // time: n
    get(key) {
        if (this.storage.has(key)) {
            this.touch(key);
            return this.storage.get(key);
        }
        return -1;
    }

    // time: n where n is cap
    touch(key) {
        const idx = this.order.indexOf(key);
        if (idx === -1) {
            this.order.unshift(key);
            return;
        }

        // need to pull values in reverse
        for (let i=idx; i>0; i--) {
            this.order[i]=this.order[i-1];
        }
        this.order[0]=key;
    }

    /**
     * @param {number} key
     * @param {number} value
     * @return {void}
     */
    // time: n
    put(key, value) {
        this.touch(key);
        if (this.storage.has(key)) {
            this.storage.set(key, value)
        } else {
            this.storage.set(key, value);
            while (this.order.length > this.cap) {
                const del = this.order.pop();
                this.storage.delete(del)
            }
        }
    }
    
}
