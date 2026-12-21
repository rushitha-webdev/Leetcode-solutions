class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price=prices[0]
        max_profit=0
        for i in range(1,len(prices)):
            profit=prices[i]-min_price 
            if profit > max_profit:
                max_profit=profit 
            if min_price > prices[i]:
                min_price=prices[i]
        return max_profit
    