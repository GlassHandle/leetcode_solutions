class Solution:
    def splitNum(self, num: int) -> int:
        num=sorted(str(num))
        a=""
        b=""
        for i in range(0,len(num),2):
            a+=num[i]
            b+=num[i+1] if i+1<len(num) else ""
        return int(a)+int(b)