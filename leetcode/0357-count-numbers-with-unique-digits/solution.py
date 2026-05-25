class Solution:
    def countNumbersWithUniqueDigits(self, n: int) -> int:
        b=1
        while n>0:
            c=9
            for i in range(9,9-n+1,-1):
                c*=i
                print(c)
            b+=c
            n-=1
        return b