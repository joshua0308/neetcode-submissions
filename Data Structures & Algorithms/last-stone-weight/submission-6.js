class Solution {
    /**
     * @param {number[]} stones
     * @return {number}
     */
    lastStoneWeight(stones) {
        let queue = new MaxPriorityQueue();
        for (let stone of stones) {
            queue.enqueue(stone);
        }
        while (queue.size() > 1) {
            let stone1 = queue.pop();
            let stone2 = queue.pop();
            if (stone1!==stone2) {
                queue.enqueue(Math.abs(stone1-stone2))
            }
        }
        return queue.size()===1 ? queue.pop() : 0;
    }
    lastStoneWeightBruteForce(stones) {
        // while array.length>1,
        // get two heaviest stones and run op
        // if same, destory both
        // if one is greater, subtract and destroy the smaller stone
        while (stones.length>1) {
            // let max = Math.max(...stones);
            // console.log({max})
            // break;
            let max1idx = 0;
            let max1 = 0;
            for (let i=0; i<stones.length; i++) {
                if (stones[i]>max1) {
                    max1idx = i
                    max1 = stones[i]
                }
            }

            let max2idx = 0;
            let max2 =0;
            for (let i=0; i<stones.length; i++) {
                if (i === max1idx) {
                    continue;
                }
                if (stones[i]>max2) {
                    max2idx = i
                    max2 = stones[i]
                }
            }

            // console.log({max1idx,max2idx,max1,max2})
            let newStones = [];
            for (let i=0; i<stones.length; i++) {
                if (i===max1idx || i===max2idx) {
                    continue;
                }
                newStones.push(stones[i])
            }
            if (max1!==max2)  {
                let newStone = Math.abs(max1-max2);
                newStones.push(newStone)
            }
            stones=newStones;
        }

        if (stones.length) {
            return stones[0]
        } else {
            return 0
        }

        // time: n * n where first n is for the outer while loop and 3n for inner loop
        // space: n for the new stones arr
    }
}
