class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        best_profit = 0
        min_price = prices[0]
        for i in range(1,len(prices)):
            if prices[i] - min_price > best_profit:
                best_profit = prices[i] - min_price
            if prices[i] < min_price:
                min_price = prices[i]
        return best_profit
