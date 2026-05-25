class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        ans=0
        for i in range(0,k):
            ans+=cardPoints[i]
        i=k-1
        temp=ans
        while i>=0:
            temp+=cardPoints[len(cardPoints)-k+i]-cardPoints[i]
            ans=max(ans,temp)
            i-=1
        return ans