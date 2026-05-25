from collections import defaultdict
class Solution:
    def countLargestGroup(self, n: int) -> int:
        a=defaultdict(int)
        for b in range(1,n+1):
            c=sum(int(d)for d in str(b))
            a[c]+=1
        d=max(a.values())
        return sum(1 for v in a.values()if v==d)