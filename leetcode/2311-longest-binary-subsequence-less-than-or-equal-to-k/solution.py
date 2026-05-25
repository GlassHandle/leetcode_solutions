class Solution:
    def longestSubsequence(self, s: str, k: int) -> int:
        t=0
        i=len(s)-1
        a=s.count('0')
        ans=0
        b=0
        while i>=0 and t+int(s[i])*(2**b)<=k:
            t=t+int(s[i])*(2**b)
            ans+=1
            if s[i]=='0':
                a-=1
            i-=1
            b+=1
            print(t)
        return a+ans