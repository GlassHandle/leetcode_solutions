class Solution:
    def candy(self, rating: List[int]) -> int:
        ans=[1]*len(rating)
        for i in range(1,len(rating)):
            if rating[i-1]<rating[i]:
                ans[i]=ans[i-1]+1
        for i in range(len(rating)-2,-1,-1):
            if rating[i+1]<rating[i]:
                ans[i]=max(ans[i],ans[i+1]+1)
        return sum(ans)