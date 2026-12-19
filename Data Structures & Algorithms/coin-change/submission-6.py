class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # recursive
        cache = {}
        
        # amount 2
        # coin 2
        def dfs(n):
            if n < 0:
                return amount+1
            
            if n == 0:
                return 0

            if n in cache:
                return cache[n]
                
            # min_count
            min_count = amount+1
            # for coin in coins:
            # count = 1 + dfs(n-coin)
            for coin in coins:
                min_count = min(min_count, 1+dfs(n-coin))

            cache[n] = min_count
            
            return min_count

        res = dfs(amount)
        return res if res != amount+1 else -1

    def coinChangeDP(self, coins: List[int], amount: int) -> int:
        """
        coins= 1,2,3
        amount= 4

        arr = [ 0 1 2 3 4 ]
              [ 0 5 5 5 5 ]
        """
        arr = [amount+1] * (amount+1)
        arr[0] = 0

        # time: amount
        for i in range(1, amount+1):
            # time: # coins
            for coin in coins:
                if (i - coin) >= 0:
                    arr[i] = min(arr[i], arr[i-coin] + 1)

        return -1 if arr[amount] == amount + 1 else arr[amount]
        # time:  amount * # coins
        # space: amount


        