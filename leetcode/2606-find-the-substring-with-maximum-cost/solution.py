class Solution:
    def maximumCostSubstring(self, s: str, chars: str, vals: List[int]) -> int:
        a=defaultdict(int)
        for i in range(1,27):
            a[chr(96+i)]=i
        for i in range(len(chars)):
            a[chars[i]]=vals[i]
        ans=0
        curr=0
        for i in range(0,len(s)):
            curr+=a[s[i]]
            if curr<0:
                curr=0
            else:
                ans=max(curr,ans)
        return ans