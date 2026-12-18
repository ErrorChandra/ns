class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # intuition: get the biggest increasing gap since only purchase once, sell once.
        # on each day, find max profit given the array O(n^2)
        # but I think if I know the maximum profit 'suffix'ly, I should be able to trace back and know the max I can get
        #  [10,1,5,6,7,1]
        #  [ 6,6,2,1,0,0] - max possible profit from each index - return index[0]
        #  [10,8,7,5,12]
        #  [ 7,7,7,7,0]

        # I am confused on the DP itself
        # how about finding out the maxProfit given an index

        # edge case, I need two array at least to make this works
        if len(prices) <= 1:
            return 0
        
        maxProfit = 0

        for i in range(len(prices)-1, 0, -1):
            # find the max on the left side from last index until second index
            for j in range(i-1, -1, -1):
                # loop until first index using previous index
                maxProfit = max(maxProfit, prices[i] - prices[j])

        return maxProfit