class Solution:
    def maxSatisfaction(self, satisfaction: List[int]) -> int:
        satisfaction.sort(reverse=True)
        ans=0
        curr=0
        total=0
        for i in range(len(satisfaction)):
            curr+=satisfaction[i]
            if curr<0:
                break
            total+=curr
            ans=max(total,ans)
        return ans