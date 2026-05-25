class Solution:
    def binaryGap(self, n: int) -> int:
        n=bin(n)
        x=0
        l=0
        for i in range(2,len(n)):
            if n[i]=='1':
                if x>l:
                    l=x
                x=0
            x+=1
        return l