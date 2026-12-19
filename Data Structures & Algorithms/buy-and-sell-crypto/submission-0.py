class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        lowest profit = 0
        profit = sell(t + n) - buy(t)

        if price go down, reset buy price
        if price is higher than buy price, calculate profit
        """

        buy = prices[0]
        profit = 0

        for price in prices:
            if price > buy:
                profit = max(price - buy, profit)
            
            if price < buy:
                buy = price

        return profit
        