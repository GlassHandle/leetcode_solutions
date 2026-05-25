class Solution:
    def countDigits(self, num: int) -> int:
        n=list(str(num))
        g=0
        for i in range(len(n)):
            if num%int(n[i])==0:
                g+=1
        return g