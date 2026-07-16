class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:
        dp=[]
        for i in range(0,len(prices)+1):
            dp.append([0 for j in range(2*k+1)])
        for i in range(len(prices)-1,-1,-1):
            for j in range(1,2*k+1):
                if j%2==1:
                    dp[i][j]=max(prices[i]+dp[i+1][j-1],dp[i+1][j])
                else:
                    dp[i][j]=max(-prices[i]+dp[i+1][j-1],dp[i+1][j])
        return dp[0][2*k]