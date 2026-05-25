class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        a=list(columnTitle)[::-1]
        b=0
        for i in range(0,len(a)):
                b=b+((ord(a[i])-64)*(26**(i)))
        return b