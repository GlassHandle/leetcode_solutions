class Solution:
    def maximumHappinessSum(self, happiness: List[int], k: int) -> int:
        happiness.sort()
        ans=0
        k-=1
        while k>=0:
            if ans<0:
                ans=0
            ans+=happiness[-k-1]-k
            k-=1
        return ans