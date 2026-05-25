class Solution:
    def checkDivisibility(self, n: int) -> bool:
        temp=n
        temp1=0
        temp2=1
        while temp>0:
            a=temp%10
            temp//=10
            temp1+=a
            temp2*=a
        else:
            return n//(temp1+temp2)*(temp1+temp2)==n