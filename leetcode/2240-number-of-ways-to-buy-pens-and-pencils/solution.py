class Solution:
    def waysToBuyPensPencils(self, total: int, cost1: int, cost2: int) -> int:
        if cost2 > cost1:
            cost1, cost2 = cost2, cost1
        ans=0
        i=0
        while cost1*i<=total:
            ans+=(total-cost1*i)//cost2+1
            i+=1
        return ans