class Solution:
    def numberOfSteps(self, num: int) -> int:
        if num==0:
            return 0
        i=0
        while num>0:
            if num%2==1:
                i+=1
            num//=2
            i+=1
        return i-1
                