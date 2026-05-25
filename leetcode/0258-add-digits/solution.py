class Solution:
    def addDigits(self, num: int) -> int:
        while len(str(num))>1:
            b=str(num)
            c=0
            for i in range(0,len(b)):
                c+=int(b[i])
            num=c
        return num