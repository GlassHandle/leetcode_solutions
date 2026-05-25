class Solution:
    def rotatedDigits(self, n: int) -> int:
        a=[0]*(n+1)
        for i in range(1,n+1):
            if i<10:
                if i in [1,8]:
                    a[i]=0
                elif i in [2,5,6,9]:
                    a[i]=1
                else:
                    a[i]=-1
            elif a[i//10]==-1:
                a[i]=-1
            else:
                if i%10 in [3,7,4]:
                    a[i]=-1
                elif i%10 in [2,5,6,9]:
                    a[i]=1
                else:
                    a[i]=a[i//10]
        return a.count(1)