class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        

        maxi=0
        for i in range(len(prices)):
            for j in range(i+1,len(prices)):
                x=prices[j]-prices[i]
                maxi=max(x,maxi)
        if maxi<0:
            return 0
        return maxi

            
        