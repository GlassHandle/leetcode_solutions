class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        if a<b:
            swap=a
            a=b
            b=swap
        l=0
        for i in range(1,b+1):
            if b%i==0 and a%i==0:
                l+=1
        return l