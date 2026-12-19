class Solution {
    /**
     * @param {number[]} temperatures
     * @return {number[]}
     */
    dailyTemperatures(temperatures) {
        // [2, 1, 1, 3]
        //  0  1  2  3
        const stack = [];
        const res = [];
        for (let i=0; i < temperatures.length; i++) {
            const cur = temperatures[i];
            // push when current <= stack.top (value, index)
            // pop when current > stack.top
            while (stack.length && cur > stack[stack.length-1][0]) {
                const popped = stack.pop();
                // console.log({ cur, i, popped })
                res[popped[1]] = i - popped[1];
            }
            stack.push([cur, i]);
        }
        while (stack.length) {
            const [val, idx] = stack.pop();
            res[idx] = 0
        }
        return res;
    }
}
