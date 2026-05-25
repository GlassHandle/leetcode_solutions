class Solution:
    def maxScore(self, s: str) -> int:
        max=s[1:].count("1")
        print(max)
        print(s[0])
        if s[0]=='1':
            n=max
        else:
            max=max+1
        n=max
        for i in range(1,len(s)-1):
            if s[i]=='0':
                max+=1
            else:
                max-=1
            print(max)
            if max>n:
                n=max
        return n