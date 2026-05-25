class Solution:
    def numSplits(self, s: str) -> int:
        a=defaultdict(int)
        b=Counter(s)
        ans=0
        for i in s:
            a[i]+=1
            b[i]-=1
            if b[i] == 0:
                del b[i]
            if len(a.keys())==len(b.keys()):
                ans+=1
        return ans