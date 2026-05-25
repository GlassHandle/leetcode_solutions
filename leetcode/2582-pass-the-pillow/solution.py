class Solution:
    def passThePillow(self, n: int, time: int) -> int:
        x=time%(n-1)
        if (time//(n-1))%2==1:
            return n-x
        else:
            return 1+x