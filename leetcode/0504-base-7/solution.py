class Solution:
    def convertToBase7(self, num: int) -> str:
        if num==0:
            return "0"
        t=True
        if num<0:
            num=0-num
            t=False
        s=""
        while num>0:
            s= str(num%7) +s
            num//=7
        if t==True:
            return s
        return "-"+s