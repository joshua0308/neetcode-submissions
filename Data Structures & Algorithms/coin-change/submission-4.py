class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        """
        coins= 1,2,3
        amount= 4

        arr = [ 0 1 2 3 4 ]
              [ 0 5 5 5 5 ]
        """
        arr = [amount+1] * (amount+1)
        arr[0] = 0
        for i in range(1, amount+1):
            # print('i', i, arr)
            for coin in coins:
                if (i - coin) >= 0:
                    arr[i] = min(arr[i], arr[i-coin] + 1)

        return -1 if arr[amount] == amount + 1 else arr[amount]


        