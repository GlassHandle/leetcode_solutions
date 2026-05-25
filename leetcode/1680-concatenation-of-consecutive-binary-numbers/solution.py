class Solution:
    def concatenatedBinary(self, n: int) -> int:
        s=""
        l=0
        for i in range(0,n+1):
            l=bin(i)
            l=l.replace("0b","")
            s=s+l
        return int(s,2)%1000000007