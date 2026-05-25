class Solution:
    def largestOddNumber(self, num: str) -> str:
        a=len(num)
        b=len(num)
        for i in range(a-1,-1,-1):
            if num[i] in "13579":
                break
            b-=1
        return num[:b]