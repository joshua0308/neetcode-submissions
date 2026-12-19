class Solution {
    /**
     * @param {number[]} temperatures
     * @return {number[]}
     */
    dailyTemperatures(temperatures) {
        // intuition
        // keep a stack in decreasing temp order with its value and index
        // every time we see a temp that is higher than the top temp in the stack, we pop until the current temp is the highest
        // filling the res array with 0 helps not having to deal with temps in stack that did not find a warmer temp
        const stack = [];
        const res = Array(temperatures.length).fill(0)

        // linear
        for (let i=0; i < temperatures.length; i++) {
            const cur = temperatures[i];
            // push when current <= stack.top (value, index)
            // pop when current > stack.top

            // the inner loop runs at most n times in total
            // each temp is pushed and popped at most once
            // count the total work instead of er-iteration work
            // total work = # of pushes + # of pops
            // n + (<= n) = O(n)
            while (stack.length && cur > stack[stack.length-1][0]) {
                const popped = stack.pop();
                // console.log({ cur, i, popped })
                res[popped[1]] = i - popped[1];
            }
            stack.push([cur, i]);
        }

        return res;
    }
}
