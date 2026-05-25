class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        e=[]
        f=[]
        c=len(a)
        d=len(b)
        for i in range(0,len(s)):
            if i<len(s)-c+1:
                if s[i:i+c]==a:
                    e.append(i)
            if i<len(s)-d+1:
                if s[i:i+d]==b:
                    f.append(i)
        ans=[]
        l=0
        for i in range(0,len(e)):
            for j in range(l,len(f)):
                if abs(e[i]-f[j])<=k:
                    ans.append(e[i])
                    l=j
                    break
        return ans