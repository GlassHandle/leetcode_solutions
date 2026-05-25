from collections import Counter
class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
        ans=list(Counter(arr).values())
        ans.sort()
        l=len(ans)
        i=0
        while k>0:
            l-=1
            k-=ans[i]
            i+=1
        if k==0:
            return l
        return l+1
