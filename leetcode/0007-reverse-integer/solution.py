class Solution:
    def reverse(self, x: int) -> int:
        if x<0:
            b=str(x)
            d=False
            b=b.replace("-","")
            b=b[::-1]
            b=int(b)
        else:
            b=str(x)
            d=True
            b=b[::-1]
            b=int(b)
        if b>2**31-1:
            return 0
        elif int("-" + str(b))<-(2**31-1):
            return 0
        elif d == True:
            return b
        else:
            return int("-" + str(b))
