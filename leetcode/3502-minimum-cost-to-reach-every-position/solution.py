class Solution:
    def minCosts(self, cost: List[int]) -> List[int]:
        smallest=cost[0]
        ans=[]
        for i in cost:
            if i<smallest:
                smallest=i
                ans.append(smallest)
            else:
                ans.append(smallest)
        return ans