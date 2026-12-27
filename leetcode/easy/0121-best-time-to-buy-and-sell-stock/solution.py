class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        maxiprofit=0
        buy=prices[0]
        for i in range(1,len(prices)):
            profit=prices[i]-buy
            if prices[i]<buy:
                buy=prices[i]
            maxiprofit=max(maxiprofit,profit)
        return maxiprofit

        