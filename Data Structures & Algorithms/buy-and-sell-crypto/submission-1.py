class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        two pointers
        left pointer for buy
        right pointer for sell

        if right < left, move left pointer to where right is
        continue until right reaches the end
        """

        l = 0
        r = 0
        profit = 0

        while r < len(prices):
            buy = prices[l]
            sell = prices[r]
            profit = max(profit, sell - buy)

            if sell < buy:
                l = r
            r += 1
        
        return profit

    def maxProfitDP(self, prices: List[int]) -> int:
        """
        lowest profit = 0
        profit = sell(t + n) - buy(t)

        if price go down, reset buy price
        if price is higher than buy price, calculate profit

        time: linear
        space: constant
        """

        buy = prices[0]
        profit = 0

        for price in prices:
            if price > buy:
                profit = max(price - buy, profit)
            
            if price < buy:
                buy = price

        return profit
        