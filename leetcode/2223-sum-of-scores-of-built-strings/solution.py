class Solution:
    def sumScores(self, s: str) -> int:
        MOD=pow(2,47)-1
        l=27
        x=[0]*(len(s)+1)
        p=[1]*(len(s)+1)
        for i in range(len(s)):
            x[i+1]=((ord(s[i])-96)+x[i]*l)%MOD
            p[i+1]=(p[i]*l)%MOD
        ans=0
        for i in range(len(s)):
            low=0
            high=len(s)-i
            while low<=high:
                mid=(low+high)//2
                temp1=x[mid]
                temp2=(x[i+mid]-x[i]*p[mid])%MOD
                if temp1==temp2:
                    low=mid+1
                else:
                    high=mid-1
            ans+=high
        return ans