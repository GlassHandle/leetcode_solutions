class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        s=0
        temp=x
        while temp>0:
            s+=temp%10
            temp//=10
        return s if x%s==0 else -1