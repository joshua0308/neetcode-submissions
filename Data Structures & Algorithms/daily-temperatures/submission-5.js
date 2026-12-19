class Solution {
    /**
     * @param {number[]} temperatures
     * @return {number[]}
     */
    dailyTemperatures(temperatures) {
        const stack = [];
        const res = [];
        // linear (100 N)
        for (let i=0; i < temperatures.length; i++) {
            const cur = temperatures[i];
            // push when current <= stack.top (value, index)
            // pop when current > stack.top

            // linear because stack length has a limit of 100
            while (stack.length && cur > stack[stack.length-1][0]) {
                const popped = stack.pop();
                // console.log({ cur, i, popped })
                res[popped[1]] = i - popped[1];
            }
            stack.push([cur, i]);
        }

        // constant because stack length is 100 at max
        while (stack.length) {
            const [_, idx] = stack.pop();
            res[idx] = 0
        }
        return res;
    }
}
