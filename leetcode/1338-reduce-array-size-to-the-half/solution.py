class Solution:
    def minSetSize(self, arr: List[int]) -> int:
        f=Counter(arr)
        f=sorted(f.values(),reverse=True)
        half=len(arr)//2
        ans=0
        r=0
        for i in f:
            ans+=i
            r+=1
            if ans>=half:
                return r