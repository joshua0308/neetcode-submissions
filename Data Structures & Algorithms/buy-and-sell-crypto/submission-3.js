class Solution {
    /**
     * @param {number[]} prices
     * @return {number}
     */
    maxProfit(prices) {
        // min profit is 0
        // you need to purchase before you can sell
        // buy when you see a lower price
        // calculate profit at every point
        if (prices.length < 2) {
            return 0
        }
        let profit = 0;
        let buy = prices[0];
        for (let i=1; i<prices.length; i++) {
            profit = Math.max(profit, prices[i]-buy);
            buy = Math.min(buy, prices[i]);
        }

        return profit;
        // time: n
        // space: constant
    }
}
