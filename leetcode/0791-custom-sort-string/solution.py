from collections import Counter
class Solution:
    def customSortString(self, order: str, s: str) -> str:
        a=Counter(s)
        ans=""
        for i in order:
            if a[i]:
                ans+=a[i]*i
                a[i]=0
        for i in a.keys():
            if a[i]>0:
                ans+=a[i]*i
        return ans