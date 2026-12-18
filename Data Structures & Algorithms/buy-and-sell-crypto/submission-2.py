class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # need edge case for DP
        if len(prices) <= 1:
            return 0
        
        minBuy = prices[0]
        maxProfit = 0

        #[10,3,1,4,7,1]

        # loop from first index
        for i in range(len(prices)):
            sellToday= prices[i] - minBuy

            # we should sell this price
            if sellToday > maxProfit:
                maxProfit = sellToday
            
            # we found potentially best value
            if prices[i] < minBuy:
                minBuy = prices[i]

        return maxProfit